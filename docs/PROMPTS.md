# PROMPTS.md

## Parte 2 - Optimización de prompt

### 1. Prompt original

> Resume el siguiente texto: [texto completo de condiciones de póliza]. Devuelve solo un resumen corto y preciso.

### 2. Problema identificado

El prompt original es funcional, pero demasiado general. No define con precisión qué debe conservarse, qué debe omitirse, cuál debe ser la extensión máxima, qué estructura debe tener la respuesta ni cómo evitar interpretaciones adicionales. En textos jurídicos o aseguradores, un resumen demasiado libre puede perder elementos críticos como plazos, obligaciones, coberturas, exclusiones, vigencia, mora o beneficiario.

### 3. Prompt optimizado

```text
Actúa como un analista experto en documentos de seguros. Resume el texto suministrado en español, manteniendo únicamente la información esencial y verificable.

Instrucciones:
1. El resumen debe tener máximo 5 viñetas.
2. No agregues información que no esté explícitamente en el texto.
3. Conserva datos críticos: plazos, obligaciones de aviso, valor asegurado, coberturas, vigencia, forma de pago, exclusiones y condiciones de terminación por mora.
4. Usa lenguaje claro, preciso y neutral.
5. No incluyas opiniones, recomendaciones, interpretación legal ni conclusiones adicionales.
6. Si hay errores de redacción en el texto original, no los menciones; resume el sentido contractual.

Texto a resumir:
[PEGAR AQUÍ EL TEXTO COMPLETO]

Salida esperada:
- Viñeta 1
- Viñeta 2
- Viñeta 3
- Viñeta 4
- Viñeta 5
```

### 4. Resumen esperado con el prompt optimizado

- Seguros Sura debe avisar por escrito a BANCO cualquier revocación o modificación de la póliza con al menos 30 días de anticipación.
- El asegurado o beneficiario debe informar la ocurrencia del siniestro a Seguros Sura dentro de los 30 días calendario siguientes a conocerlo; Seguros Sura avisará a BANCO dentro de 10 días hábiles.
- En caso de mora en el pago de la prima, se informará al beneficiario oneroso con máximo 30 días de anticipación, manteniendo la cobertura durante ese periodo.
- La póliza tiene un valor asegurado de $98.500.000 por fallecimiento y cubre muerte por cualquier causa e incapacidad total y permanente bajo las condiciones establecidas.
- El seguro inicia desde la hora 24:00 del día de expedición, puede cederse en titularización de cartera, se paga anualmente por cobro bancario y sus exclusiones están en el clausulado y la carátula.

### 5. Mejoras realizadas y justificación

| Mejora | Justificación |
|---|---|
| Se definió un rol: analista experto en documentos de seguros | Orienta al modelo hacia el dominio correcto y reduce respuestas genéricas. |
| Se limitó la salida a máximo 5 viñetas | Controla longitud, estructura y legibilidad. |
| Se prohibió agregar información no explícita | Reduce alucinaciones y conclusiones no soportadas. |
| Se indicaron datos críticos a conservar | Evita que el resumen omita obligaciones, plazos, valor asegurado o coberturas. |
| Se pidió lenguaje neutral y sin interpretación legal | Minimiza respuestas irrelevantes o asesoría no solicitada. |
| Se definió formato de salida | Hace que el resultado sea más consistente y evaluable. |

### 6. Cómo la versión optimizada evita respuestas irrelevantes

La versión optimizada evita respuestas irrelevantes porque delimita el rol, el objetivo, la extensión, el formato y las restricciones de contenido. En lugar de pedir simplemente “resume”, especifica qué elementos contractuales deben permanecer, qué tipo de lenguaje se debe usar y qué tipo de contenido está prohibido. Esto reduce el riesgo de que el modelo incluya opiniones, análisis legal, recomendaciones comerciales o detalles secundarios que no aportan al resumen solicitado.

### 7. Ejemplo comparativo

#### Resultado probable con prompt original

```text
La póliza de Seguros Sura establece condiciones de aviso, cobertura, pago y exclusiones. Cubre fallecimiento e incapacidad total y permanente, tiene un valor asegurado y puede ser cedida en caso de titularización de cartera.
```

Problema: el resumen es corto, pero pierde plazos, obligaciones específicas, valor asegurado, forma de pago y condiciones de terminación por mora.

#### Resultado con prompt optimizado

```text
- Seguros Sura debe avisar por escrito a BANCO cualquier revocación o modificación de la póliza con al menos 30 días de anticipación.
- El asegurado o beneficiario debe informar el siniestro dentro de los 30 días calendario siguientes a conocerlo; Seguros Sura avisará a BANCO dentro de 10 días hábiles.
- En mora del pago de la prima, se informará al beneficiario oneroso con máximo 30 días de anticipación, manteniendo cobertura durante ese periodo.
- La póliza asegura $98.500.000 por fallecimiento y cubre muerte por cualquier causa e incapacidad total y permanente bajo las condiciones del clausulado.
- El seguro inicia desde la hora 24:00 del día de expedición, se paga anualmente por cobro bancario y sus exclusiones están en el clausulado y la carátula.
```

Ventaja: conserva los elementos relevantes, controla la longitud y evita información no solicitada.
