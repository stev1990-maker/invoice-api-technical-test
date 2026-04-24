# Estrategia de pruebas volumétricas para la API de facturas

## 1. Definición de prueba volumétrica

Una prueba volumétrica evalúa el comportamiento de un sistema cuando debe procesar, almacenar, consultar o transferir grandes cantidades de datos. Su foco principal no es únicamente cuántos usuarios concurrentes soporta la aplicación, sino cómo responde la solución cuando el volumen de registros, transacciones, consultas y datos históricos crece de forma significativa.

En esta prueba, el sistema evaluado es una API REST de facturas con tres operaciones principales: registrar facturas, consultar una factura por identificador y buscar facturas por cliente.

## 2. Diferencia frente a pruebas de carga y estrés

| Tipo de prueba | Objetivo principal | Ejemplo aplicado a la API |
|---|---|---|
| Prueba de carga | Medir comportamiento bajo una carga esperada de usuarios o peticiones. | 100 usuarios consultando facturas simultáneamente durante 30 minutos. |
| Prueba de estrés | Llevar el sistema más allá de su límite para identificar el punto de ruptura. | Incrementar peticiones hasta que la API empiece a devolver errores 5xx. |
| Prueba volumétrica | Evaluar comportamiento con grandes volúmenes de datos y transacciones. | Cargar 1 millón de facturas y medir tiempos de búsqueda por cliente. |

## 3. Escenario propuesto

### Caso de uso

Una compañía aseguradora o financiera registra y consulta facturas asociadas a múltiples clientes. El sistema debe permitir que aplicaciones internas registren facturas y que usuarios operativos consulten facturas históricas por cliente.

### Operaciones críticas

1. `POST /invoice`: registro masivo de facturas.
2. `GET /invoice/{id}`: consulta puntual por identificador.
3. `GET /invoice/search/by-client?client={clientName}`: consulta por nombre o coincidencia parcial de cliente.

### Volúmenes propuestos

| Escenario | Volumen |
|---|---:|
| Facturas base cargadas | 1.000.000 registros |
| Clientes únicos | 50.000 clientes |
| Facturas promedio por cliente | 20 facturas |
| Transacciones de creación | 100.000 POST en una ventana controlada |
| Consultas por ID | 500.000 GET por ID |
| Consultas por cliente | 100.000 búsquedas por nombre |
| Duración sugerida | 60 a 120 minutos |

## 4. Métricas y KPIs

| Métrica | Objetivo sugerido |
|---|---:|
| Tiempo de respuesta promedio | Menor a 300 ms en consultas por ID |
| Percentil 95 de respuesta | Menor a 800 ms en búsquedas por cliente |
| Tasa de error HTTP 4xx/5xx | Menor al 1% para errores no esperados |
| Throughput | Peticiones por segundo sostenibles sin degradación severa |
| Uso de CPU | Idealmente menor al 75% sostenido |
| Uso de RAM | Sin crecimiento permanente no explicado |
| Tiempo de escritura | POST estable sin bloqueos prolongados |
| Latencia de base de datos | Consultas indexadas sin full scan costoso |

## 5. Herramientas sugeridas

| Herramienta | Uso |
|---|---|
| Locust | Simulación de usuarios y escenarios de tráfico en Python. |
| JMeter | Pruebas de carga y volumetría con reportes gráficos. |
| k6 | Pruebas automatizables desde scripts. |
| Prometheus + Grafana | Monitoreo de métricas técnicas. |
| Logs de aplicación | Identificación de errores, latencias y trazabilidad. |
| SQLite/PostgreSQL/SQL Server metrics | Análisis de consultas, índices y bloqueos. |

## 6. Estrategia de ejecución

### Fase 1: Preparación

- Definir el ambiente de pruebas.
- Crear datos sintéticos de facturas.
- Garantizar que existan índices sobre `invoice_number`, `id` y `client_name`.
- Definir umbrales de éxito y fallo.
- Activar logs de aplicación y monitoreo de recursos.

### Fase 2: Carga inicial de datos

- Insertar 1.000.000 de facturas sintéticas.
- Validar distribución realista de clientes.
- Confirmar que la API responde correctamente después de la carga.

### Fase 3: Ejecución de tráfico

- Simular creación de facturas con `POST /invoice`.
- Simular consultas aleatorias con `GET /invoice/{id}`.
- Simular búsquedas parciales por cliente.
- Incrementar progresivamente la tasa de peticiones.

### Fase 4: Análisis

- Revisar tiempos promedio, percentiles y errores.
- Comparar métricas contra criterios de éxito.
- Identificar endpoints con degradación.
- Revisar consultas lentas e índices.

## 7. Simulación de alto volumen

Para simular alto volumen se puede usar Locust con usuarios virtuales que ejecuten operaciones distribuidas así:

| Operación | Peso sugerido |
|---|---:|
| Consultar factura por ID | 50% |
| Buscar facturas por cliente | 35% |
| Crear factura | 15% |

Esto representa un escenario realista donde la mayoría de operaciones son de lectura y una menor proporción corresponde a creación de registros.

## 8. Criterios de éxito

La prueba se considera exitosa si:

- La API mantiene disponibilidad durante toda la ejecución.
- El porcentaje de errores no esperados es inferior al 1%.
- Las consultas por ID mantienen tiempos estables.
- Las búsquedas por cliente no presentan degradación severa con alto volumen histórico.
- No se evidencia crecimiento anómalo de memoria.
- La base de datos no presenta bloqueos críticos.

## 9. Criterios de fallo

La prueba falla si:

- La API devuelve errores 5xx sostenidos.
- Los tiempos de respuesta crecen progresivamente sin recuperación.
- La búsqueda por cliente se vuelve inutilizable por falta de índices.
- El proceso consume memoria de forma creciente hasta degradarse.
- La base de datos presenta bloqueos o tiempos de espera recurrentes.

## 10. Posibles cuellos de botella

| Cuello de botella | Causa probable | Solución sugerida |
|---|---|---|
| Búsqueda lenta por cliente | Falta de índice o uso de búsquedas parciales costosas | Crear índices, normalizar nombre cliente, usar motor de búsqueda si escala demasiado. |
| Escrituras lentas | Bloqueos o commits frecuentes | Optimizar transacciones, batch insert para cargas masivas. |
| Alto uso de CPU | Serialización excesiva o consultas ineficientes | Paginación, selección limitada de columnas, profiling. |
| Alto uso de RAM | Respuestas con demasiados registros | Implementar paginación y límites de respuesta. |
| Errores 401 en pruebas | Falta de API Key en simulador | Configurar headers correctamente. |
| Saturación del servidor | Pocos workers o configuración insuficiente | Ejecutar Uvicorn/Gunicorn con múltiples workers. |

## 11. Recomendaciones de mejora

- Agregar paginación a la búsqueda por cliente.
- Crear índices sobre campos de búsqueda frecuente.
- Usar PostgreSQL o SQL Server en ambiente productivo.
- Implementar trazabilidad con correlation IDs.
- Separar lectura y escritura si el volumen crece.
- Usar caché para consultas repetitivas.
- Implementar monitoreo desde el inicio.
