# Operación en campo — reglas estrictas

## Durante la captura
- No operar laptop mientras conduces solo
- Si necesitas marcar evento, hacerlo detenido o con acompañante
- No cambiar configuración CAN en marcha
- No reconectar el adaptador en movimiento
- No abrir/cerrar herramientas innecesarias

## Después de cada sesión
- Revisar `manifest.json`
- Confirmar cantidad de frames
- Confirmar que sí existen archivos en `/logs`
- Agregar eventos manuales relevantes
- Exportar copia de seguridad si fue una sesión valiosa

## Si el heartbeat reporta `can_stale=True`
- revisar adaptador
- revisar cable
- revisar interfaz `can0`
- NO asumir que la sesión sigue siendo válida