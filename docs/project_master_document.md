# AURIXCITY — Vehicle Catalog 2026

## Descripción
Catálogo maestro de vehículos candidatos para integración en AURIXCITY.

Este archivo clasifica los vehículos por:
- categoría
- electrificación
- dificultad estimada de integración
- prioridad operativa
- ruta recomendada de pruebas

---

# Ruta principal de pruebas AURIXCITY

## Ruta estándar
**Farmatodo Normandía, Bogotá ↔ Peaje La Calera, Cundinamarca**

### Objetivo
Generar datasets repetibles y comparables para:
- CAN logging
- análisis de estabilidad
- detección de señales
- validación multi-sesión
- futuras capas ADAS / autonomía

### Tipos de sesión recomendados
- `day0_static`
- `parking_probe`
- `normandia_la_calera`
- `weekly_repeat_route`

---

# PICKUP

| Marca | Modelo | Electrificación | Dificultad | Prioridad | Ruta |
|---|---|---:|---:|---:|---|
| Foton | Tunland V7 | Hybrid | Media | Easy | Normandía ↔ La Calera |
| Foton | Tunland V9 | Hybrid | Media | Easy | Normandía ↔ La Calera |
| Foton | Tunland G7 | Diesel | Media | Easy | Normandía ↔ La Calera |
| Foton | Mars 7 | Hybrid | Media | Easy | Normandía ↔ La Calera |
| Foton | Mars 9 | Hybrid | Media | Easy | Normandía ↔ La Calera |
| BYD | Shark | PHEV | Alta | Hard | Normandía ↔ La Calera |
| Ford | F-150 | Hybrid | Alta | Hard | Normandía ↔ La Calera |
| Ford | Ranger | Diesel / Gasoline | Media | Easy | Normandía ↔ La Calera |
| Nissan | Frontier | Gasoline | Media | Easy | Normandía ↔ La Calera |
| Chevrolet | Silverado 1500 | Gasoline | Alta | Hard | Normandía ↔ La Calera |
| Chevrolet | Colorado | Gasoline | Media | Easy | Normandía ↔ La Calera |
| Volkswagen | Amarok | Diesel | Media | Easy | Normandía ↔ La Calera |
| Mitsubishi | L200 / Triton | Diesel | Media | Easy | Normandía ↔ La Calera |
| Hyundai | Santa Cruz | Gasoline / Hybrid | Media | Medium | Normandía ↔ La Calera |
| RAM | 1500 | Hybrid / Gasoline | Alta | Hard | Normandía ↔ La Calera |
| GMC | Canyon | Gasoline | Media | Medium | Normandía ↔ La Calera |
| GMC | Sierra | Gasoline / Hybrid | Alta | Hard | Normandía ↔ La Calera |

---

# SUV

| Marca | Modelo | Electrificación | Dificultad | Prioridad | Ruta |
|---|---|---:|---:|---:|---|
| BYD | Atto 3 / Yuan Plus | EV | Alta | Hard | Normandía ↔ La Calera |
| BYD | Seal U / Song Plus | PHEV / EV | Alta | Hard | Normandía ↔ La Calera |
| BYD | Sealion 7 | EV | Alta | Hard | Normandía ↔ La Calera |
| BYD | Tang | EV / PHEV | Alta | Hard | Normandía ↔ La Calera |
| Toyota | RAV4 | Hybrid | Media | Easy | Normandía ↔ La Calera |
| Toyota | Highlander | Hybrid | Media | Medium | Normandía ↔ La Calera |
| Toyota | Crown Signia | Hybrid | Media | Medium | Normandía ↔ La Calera |
| Toyota | 4Runner | Hybrid / Gasoline | Media | Easy | Normandía ↔ La Calera |
| Ford | Escape | Hybrid / Gasoline | Media | Medium | Normandía ↔ La Calera |
| Ford | Explorer | Hybrid / Gasoline | Alta | Hard | Normandía ↔ La Calera |
| Ford | Expedition | Gasoline | Alta | Hard | Normandía ↔ La Calera |
| Ford | Everest | Diesel | Media | Easy | Normandía ↔ La Calera |
| Ford | Bronco | Gasoline | Media | Medium | Normandía ↔ La Calera |
| Nissan | Rogue | Gasoline | Media | Easy | Normandía ↔ La Calera |
| Nissan | Pathfinder | Gasoline | Media | Medium | Normandía ↔ La Calera |
| Nissan | X-Trail | Hybrid / Gasoline | Media | Easy | Normandía ↔ La Calera |
| Nissan | Patrol / Armada | Gasoline | Alta | Hard | Normandía ↔ La Calera |
| Chevrolet | Equinox | EV / Gasoline | Media | Medium | Normandía ↔ La Calera |
| Chevrolet | Traverse | Gasoline | Alta | Hard | Normandía ↔ La Calera |
| Chevrolet | Tahoe | Gasoline | Alta | Hard | Normandía ↔ La Calera |
| Chevrolet | Suburban | Gasoline | Alta | Hard | Normandía ↔ La Calera |
| Chevrolet | Blazer | EV / Gasoline | Media | Medium | Normandía ↔ La Calera |
| Chevrolet | Trailblazer | Gasoline | Media | Medium | Normandía ↔ La Calera |
| Volkswagen | Atlas | Gasoline | Media | Easy | Normandía ↔ La Calera |
| Volkswagen | Atlas Cross Sport | Gasoline | Media | Medium | Normandía ↔ La Calera |
| Volkswagen | ID.4 | EV | Alta | Hard | Normandía ↔ La Calera |
| Volkswagen | Tiguan | Gasoline / Hybrid | Media | Easy | Normandía ↔ La Calera |
| Volkswagen | Teramont | Gasoline | Media | Medium | Normandía ↔ La Calera |
| Mitsubishi | Outlander | Gasoline / Hybrid | Media | Medium | Normandía ↔ La Calera |
| Mitsubishi | Outlander PHEV | PHEV | Alta | Hard | Normandía ↔ La Calera |
| Mitsubishi | Montero Sport / Pajero Sport | Diesel | Media | Medium | Normandía ↔ La Calera |
| Mitsubishi | Eclipse Cross | Gasoline / Hybrid | Media | Medium | Normandía ↔ La Calera |
| Mitsubishi | Xforce | Gasoline / Hybrid | Media | Medium | Normandía ↔ La Calera |
| Kia | Sorento | Hybrid / PHEV | Media | Medium | Normandía ↔ La Calera |
| Kia | Sportage | Hybrid / PHEV | Media | Easy | Normandía ↔ La Calera |
| Kia | Telluride | Gasoline | Media | Medium | Normandía ↔ La Calera |
| Hyundai | Tucson | Hybrid / PHEV | Media | Easy | Normandía ↔ La Calera |
| Hyundai | Santa Fe | Hybrid / PHEV | Media | Medium | Normandía ↔ La Calera |
| Hyundai | Palisade | Gasoline / Hybrid | Media | Medium | Normandía ↔ La Calera |
| Mazda | CX-5 | Gasoline / Hybrid | Media | Easy | Normandía ↔ La Calera |
| Mazda | CX-50 | Gasoline / Hybrid | Media | Medium | Normandía ↔ La Calera |
| Mazda | CX-90 | Hybrid / PHEV | Media | Medium | Normandía ↔ La Calera |
| Honda | CR-V | Hybrid | Media | Easy | Normandía ↔ La Calera |
| Honda | Pilot | Gasoline | Media | Medium | Normandía ↔ La Calera |
| Honda | Passport | Gasoline | Media | Medium | Normandía ↔ La Calera |
| Jeep | Grand Cherokee | Hybrid / Gasoline | Alta | Hard | Normandía ↔ La Calera |
| Jeep | Wagoneer | Gasoline | Alta | Hard | Normandía ↔ La Calera |
| GMC | Yukon | Gasoline | Alta | Hard | Normandía ↔ La Calera |

---

# SEDÁN / HATCH / MINIVAN

| Marca | Modelo | Electrificación | Dificultad | Prioridad | Ruta |
|---|---|---:|---:|---:|---|
| BYD | Dolphin | EV | Alta | Hard | Ruta urbana Bogotá |
| BYD | Seal | EV | Alta | Hard | Ruta urbana Bogotá |
| BYD | Han | EV / PHEV | Alta | Hard | Ruta urbana Bogotá |
| Toyota | Sienna | Hybrid | Media | Medium | Ruta urbana Bogotá |
| Toyota | bZ | EV | Alta | Hard | Ruta urbana Bogotá |
| Nissan | Altima | Gasoline | Media | Medium | Ruta urbana Bogotá |
| Volkswagen | Jetta | Gasoline | Media | Medium | Ruta urbana Bogotá |
| Volkswagen | Jetta GLI | Gasoline | Media | Medium | Ruta urbana Bogotá |

---

# Objetivos fáciles (primeros candidatos)

- Foton Tunland V7
- Foton Tunland V9
- Foton Tunland G7
- Foton Mars 7
- Foton Mars 9
- Ford Ranger
- Nissan Frontier
- Chevrolet Colorado
- Volkswagen Amarok
- Mitsubishi L200 / Triton
- Toyota RAV4
- Ford Everest
- Toyota 4Runner
- Volkswagen Atlas
- Volkswagen Tiguan
- Hyundai Tucson
- Kia Sportage
- Mazda CX-5
- Honda CR-V
- Nissan Rogue
- Nissan X-Trail

---

# Objetivos difíciles

- BYD Dolphin
- BYD Atto 3 / Yuan Plus
- BYD Seal
- BYD Seal U / Song Plus
- BYD Sealion 7
- BYD Tang
- BYD Han
- BYD Shark
- Toyota bZ
- Volkswagen ID.4
- Ford F-150
- Chevrolet Silverado 1500
- Chevrolet Tahoe
- Chevrolet Suburban
- GMC Sierra
- GMC Yukon
- Ford Explorer
- Ford Expedition
- Nissan Patrol / Armada
- Jeep Grand Cherokee
- Jeep Wagoneer
- Mitsubishi Outlander PHEV

---

# Orden de arranque recomendado

## Fase 1
- Foton Tunland V9
- Ford Ranger
- Nissan Frontier
- Chevrolet Colorado
- Volkswagen Amarok
- Mitsubishi L200
- Toyota RAV4

## Fase 2
- BYD Shark
- Ford F-150
- Toyota bZ
- Volkswagen ID.4
- Mitsubishi Outlander PHEV

## Fase 3
- Tahoe / Suburban / Yukon
- Patrol / Armada
- Grand Cherokee / Wagoneer
- BYD EVs grandes
