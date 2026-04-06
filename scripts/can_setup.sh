#!/usr/bin/env bash
set -e

IFACE=${1:-can0}
BITRATE=${2:-500000}

echo "[INFO] Bajando interfaz ${IFACE} si existe..."
sudo ip link set ${IFACE} down || true

echo "[INFO] Levantando ${IFACE} con bitrate ${BITRATE}..."
sudo ip link set ${IFACE} up type can bitrate ${BITRATE}

echo "[INFO] Estado de ${IFACE}:"
ip -details link show ${IFACE}