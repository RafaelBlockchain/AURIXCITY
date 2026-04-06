import glob
import json
import pandas as pd
import streamlit as st
import plotly.express as px

from core.profile_loader import VehicleProfileLoader
from core.signal_decoder import SignalDecoder
from core.vehicle_state import VehicleStateBuilder

st.set_page_config(page_title="Vehicle CAN Dashboard", layout="wide")
st.title("🚙 Vehicle CAN Dashboard")

files = sorted(
    glob.glob("data/raw_logs/*.jsonl") +
    glob.glob("data/synthetic_routes/*.jsonl") +
    glob.glob("data/sessions/**/*.jsonl", recursive=True)
)

if not files:
    st.warning("No hay logs disponibles.")
    st.stop()

vehicle_profile = st.selectbox(
    "Perfil de vehículo",
    ["generic", "foton_tunland_v9", "toyota_hilux", "ford_ranger"]
)

selected_file = st.selectbox("Selecciona un log", files)

rows = []
with open(selected_file, "r", encoding="utf-8") as f:
    for line in f:
        rows.append(json.loads(line))

df = pd.DataFrame(rows)
if df.empty:
    st.warning("Log vacío.")
    st.stop()

df["data_hex"] = df["data"].apply(lambda x: " ".join(f"{b:02X}" for b in x))

profile = VehicleProfileLoader().load(vehicle_profile)
decoder = SignalDecoder(profile)
vs = VehicleStateBuilder()

decoded_rows = []
status_rows = []

for _, row in df.iterrows():
    frame = row.to_dict()
    decoded = decoder.decode_frame(frame)
    vs.update_from_decoded(decoded)

    merged = {
        "timestamp_utc": row.get("timestamp_utc"),
        "arbitration_id_hex": row.get("arbitration_id_hex"),
    }

    status_entry = {
        "timestamp_utc": row.get("timestamp_utc"),
        "arbitration_id_hex": row.get("arbitration_id_hex"),
    }

    for k, v in decoded.items():
        if k.endswith("__status"):
            status_entry[k] = v
        else:
            merged[k] = v

    decoded_rows.append(merged)
    status_rows.append(status_entry)

decoded_df = pd.DataFrame(decoded_rows)
status_df = pd.DataFrame(status_rows)

st.subheader("Perfil cargado")
c0, c1, c2, c3 = st.columns(4)
c0.metric("Marca", profile["vehicle"].get("brand", "?"))
c1.metric("Modelo", profile["vehicle"].get("model", "?"))
c2.metric("Año", profile["vehicle"].get("year_range", "?"))
c3.metric("Plataforma", profile["vehicle"].get("platform", "?"))

st.caption(profile["vehicle"].get("notes", ""))

st.divider()

st.subheader("Resumen general")
c1, c2, c3, c4 = st.columns(4)
c1.metric("Frames", len(df))
c2.metric("IDs únicos", df["arbitration_id_hex"].nunique())
c3.metric("DLC promedio", round(df["dlc"].mean(), 2))
c4.metric("Señales definidas", sum(len(v.get("signals", {})) for v in profile.get("signals", {}).values()))

st.divider()

st.subheader("Estado actual del vehículo (último conocido)")
st.json(vs.snapshot())

st.divider()

st.subheader("Actividad por CAN ID")
id_stats = (
    df.groupby("arbitration_id_hex")
    .agg(
        count=("arbitration_id_hex", "count"),
        unique_payloads=("data_hex", "nunique")
    )
    .reset_index()
)
id_stats["variability_score"] = (id_stats["unique_payloads"] / id_stats["count"]).round(4)
st.dataframe(id_stats.sort_values("count", ascending=False), use_container_width=True)

st.divider()

st.subheader("Frames crudos")
selected_id = st.selectbox("Explorar CAN ID", sorted(df["arbitration_id_hex"].unique()))
filtered = df[df["arbitration_id_hex"] == selected_id].copy()
st.dataframe(
    filtered[["timestamp_utc", "arbitration_id_hex", "dlc", "data_hex"]].head(1000),
    use_container_width=True
)

st.divider()

st.subheader("Señales decodificadas")
if not decoded_df.empty:
    st.dataframe(decoded_df.head(1000), use_container_width=True)

    numeric_cols = [
        c for c in decoded_df.columns
        if c not in ["timestamp_utc", "arbitration_id_hex"] and decoded_df[c].dtype != "object"
    ]

    if numeric_cols:
        signal_to_plot = st.selectbox("Graficar señal", numeric_cols)
        plot_df = decoded_df[decoded_df[signal_to_plot].notna()].copy()
        if not plot_df.empty:
            fig = px.line(plot_df, y=signal_to_plot, title=f"{signal_to_plot} timeline")
            st.plotly_chart(fig, use_container_width=True)

st.divider()

st.subheader("Estado de señales (candidate / confirmed / decode_error)")
if not status_df.empty:
    status_columns = [c for c in status_df.columns if c.endswith("__status")]
    if status_columns:
        status_view = status_df[["timestamp_utc", "arbitration_id_hex"] + status_columns].copy()
        st.dataframe(status_view.head(1000), use_container_width=True)

        # Resumen por señal
        signal_status_summary = []
        for col in status_columns:
            signal_name = col.replace("__status", "")
            counts = status_df[col].value_counts(dropna=False).to_dict()
            signal_status_summary.append({
                "signal": signal_name,
                "candidate": counts.get("candidate", 0),
                "confirmed": counts.get("confirmed", 0),
                "decode_error": counts.get("decode_error", 0),
                "unknown": counts.get("unknown", 0),
            })

        signal_status_summary_df = pd.DataFrame(signal_status_summary)
        if not signal_status_summary_df.empty:
            st.subheader("Resumen de estado por señal")
            st.dataframe(signal_status_summary_df, use_container_width=True)
    else:
        st.info("Este perfil no define señales aún.")
