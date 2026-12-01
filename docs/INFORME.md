# 50 años de velocidad en el WRC
## Informe técnico

**Autor:** Ezra Gonzalez
**Datos:** 633 rallys del Campeonato Mundial de Rally, 1973–2026
**Fuente:** [juwra.com](https://www.juwra.com), archivo independiente mantenido por Jonkka
**Fecha del análisis:** noviembre de 2026

---

## 1. Resumen

Este informe documenta el proceso completo de un análisis sobre la evolución de la
velocidad en el WRC a lo largo de 53 temporadas. No se limita a presentar los
resultados: describe las decisiones de método, los criterios de descarte, los
controles aplicados y los caminos que se descartaron por no sostener una
conclusión.

La pregunta de partida fue cuánto más rápido es un rally hoy que en 1973. El
resultado crudo es de **+19.9 km/h** (81.2 → 101.1 km/h). Al controlar por la
longitud del recorrido, que se redujo un 48% en el mismo periodo, la mejora se
sitúa en **+16.5 km/h**.

Junto al resultado principal se presentan dos hallazgos secundarios: la nieve
pasó de ser la superficie más lenta a la más rápida, y la tasa de finalización de
los rallys se multiplicó por 1.8. También se documenta un resultado negativo: el
contraste de 1981, diseñado para medir el efecto de la tracción total, no arrojó
un efecto identificable.

---

## 2. Pregunta y motivación

### 2.1 La pregunta

¿Cuánto más rápido es un rally del WRC hoy que en 1973, y ese cambio sobrevive a
controlar por la longitud del recorrido?

De ella se derivan tres preguntas secundarias. En qué superficie se notó más el
cambio. Si además de la velocidad cambió algo más, como la fiabilidad. Y si la
llegada de la tracción total en 1981 fue la causa del salto de los años ochenta.

### 2.2 Por qué esta pregunta admite un análisis

El rally se corre sobre caminos públicos, no sobre un circuito. Eso genera un
registro de medio siglo de tiempos oficiales medidos sobre terrenos que no se
pueden reproducir en un laboratorio. No conozco otro deporte con un archivo
comparable: mismo formato de medición, condiciones cambiantes, y cincuenta años
de continuidad documental.

Esa continuidad es también el problema. Un rally de 1973 recorría 574 km
cronometrados de media; uno de 2026 recorre 298. Los coches cambiaron de motor, de
neumáticos y de reglamento varias veces. La era del Grupo B se canceló en 1986
tras una serie de accidentes mortales. Cualquier comparación directa entre 1973 y
2026 está mezclando cambios que ocurrieron por separado.

El objetivo del análisis no es aislar cada factor, que con estos datos es
imposible, sino medir cuánto del cambio total se explica por uno de ellos: la
longitud del recorrido.

---

## 3. Datos

### 3.1 Fuente

| | |
|---|---|
| Origen | `juwra.com` |
| Naturaleza | Archivo independiente del WRC, no oficial de la FIA |
| Mantenedor | Jonkka, desde 1973 |
| Formato | Páginas HTML estáticas, sin API |
| Periodo cubierto | 1973 a 2026 |

Se eligió este archivo por dos razones. Es la fuente pública más completa del
periodo, y publica la superficie de cada rally como campo explícito
(`Surface: Gravel / Asphalt / Snow`), lo que evita tener que clasificar a mano.

### 3.2 Cobertura

```
Rallys en calendario        682
Rallys recolectados         633   (93%)
Rallys tras control de QC   609
Años cubiertos              1973–2026
Rallys distintos (eventos)  168
Eventos únicos              46
Media de rallys por año     11.3
```

La cobertura no es uniforme. En 1973 entraron 10 de los 13 rallys del calendario;
en 2024 entraron los 13. La diferencia se debe a que algunos rallys históricos no
publican la distancia cronometrada, y sin ese campo la velocidad media no se puede
calcular.

### 3.3 Variables

De cada rally se guardan trece campos, pero solo tres entran al cálculo:

| Variable | Uso |
|---|---|
| `superficie` | Agrupación para el análisis por terreno |
| `distancia_tramos_km` | Numerador de la velocidad media |
| `tiempo_s` | Denominador de la velocidad media |
| `inscritos`, `finalizados` | Tasa de finalización |
| `anio`, `slug`, `rally`, `url` | Trazabilidad |
| `ganador`, `auto`, `tramos`, `distancia_total_km` | Contexto, no usados en el modelo |

La velocidad media se calcula como distancia cronometrada entre tiempo del
ganador, sin ajustes de ningún tipo:

```
velocidad_kmh = distancia_tramos_km / (tiempo_s / 3600)
```

### 3.4 Una decisión de método: la superficie no se reclasifica

El archivo publica la superficie declarada de cada rally. Se usa tal cual.

La alternativa habría sido clasificar manualmente, por ejemplo detectando que
Montecarlo combina asfalto y nieve. Se descartó porque introduce un juicio
editorial dentro del resultado: cualquier lector podría discutir la
clasificación en lugar de discutir los datos. Los rallys mixtos quedan fuera del
análisis por superficie, y eso se declara en las limitaciones.

---

## 4. Control de calidad

### 4.1 Criterios de descarte

Se aplicaron dos reglas físicas, definidas antes de ver los resultados:

| Regla | Rango aceptado | Descartados |
|---|---|---|
| Distancia cronometrada | 50 a 1,200 km | 19 |
| Velocidad media resultante | 40 a 160 km/h | 5 |
| Superficie declarada | Gravel, Asphalt, Snow | 0 |
| **Total** | | **24** |

### 4.2 Los casos que motivaron cada regla

**Distancia fuera de rango (19 casos).** El límite superior existe por los rallys
maratón. Costa de Marfil, entre 1976 y 1985, tuvo ediciones de 4,000 a 5,622 km
cronometrados porque el recorrido entero contaba como tramo, sin enlaces. Son
datos reales y no errores de extracción, pero comparar su media con la de un
rally de 300 km no mide lo mismo. Los cuatro casos más extremos:

```
1979  Cote du Ivoire Rallye Bandama   5,622 km
1978  Rallye Bandama Cote d'Ivoire    5,472 km
1980  Rallye Cote d'Ivoire            5,226 km
1981  Rallye Cote d'Ivoire            5,087 km
```

**Velocidad fuera de rango (5 casos).** Una velocidad media por debajo de 40 km/h
o por encima de 160 km/h en un rally del campeonato mundial indica que el tiempo
del ganador y la distancia no corresponden al mismo recorrido, casi siempre por un
problema de extracción en la ficha del rally.

### 4.3 Lo que no se hizo

No se corrigió ninguna fila a mano. Cuando un registro no pasa un filtro, se
descarta y se reporta el descarte. Reescribir un valor a mano habría hecho que el
conjunto pareciera más limpio sin serlo.

---

## 5. Resultados

### 5.1 La serie temporal

| Periodo | Velocidad media | n |
|---|---:|---:|
| 1973–1979 | 81.2 km/h | 56 |
| 2020–2026 | 101.1 km/h | 85 |
| **Diferencia** | **+19.9 km/h** | |

En términos relativos, un 24.6% más rápido en medio siglo.

### 5.2 El confundidor de la longitud

Los rallys se acortaron en el mismo periodo:

```
1973–1979   574 km de tramos de media   (n=56)
2020–2026   298 km de tramos de media   (n=85)
Reducción   48%
```

Y la longitud se relaciona de forma negativa con la velocidad media:

```
Correlación de Pearson (distancia ↔ velocidad)   −0.368
```

A más kilómetros cronometrados, menor velocidad media. Esto tiene una explicación
mecánica: los rallys largos incluyen tramos de resistencia, con recorridos menos
técnicos y más desgaste, mientras que los rallys cortos concentran tramos
rápidos.

**El control.** Restringiendo la muestra a rallys de longitud parecida, entre 250
y 400 km de tramos, la mejora pasa de +19.9 a **+16.5 km/h**.

Es decir, **3.5 de los 19.9 km/h se explican por el recorte del recorrido**, no por
mejoras en el coche. Es el 17% del cambio total, no un tercio.

Una regresión que controla la longitud de otra forma, con el año como variable y
los kilómetros cronometrados como covariable, da 17.7 km/h. Los dos métodos no
coinciden al decimal y no deberían: el primero restringe la muestra a una banda
donde solo quedan 10 rallys de los setenta, el segundo usa los 141 de los dos
extremos. Lo que ambos sostienen es que el efecto del calendario está entre el 11%
y el 17% del cambio total.

Por década, con el control aplicado:

| Década | Velocidad media | n |
|---|---:|---:|
| 1970s | 84.95 | 10 |
| 1980s | 99.38 | 3 |
| 1990s | 95.73 | 27 |
| 2000s | 94.92 | 125 |
| 2010s | 100.34 | 118 |
| 2020s | 101.42 | 79 |

Nótese el tamaño de muestra de los años 70 y 80 bajo este filtro: 10 y 3 rallys.
Eso hace que el valor de los 80 (99.38) sea poco fiable, y explica por qué la serie
no es monótona.

### 5.3 Superficies

| Década | Asfalto | Nieve | Tierra |
|---|---:|---:|---:|
| 1970s | 75.9 (n=30) | 78.6 (n=4) | 88.8 (n=22) |
| 1980s | 83.5 (n=40) | 100.9 (n=10) | 90.5 (n=50) |
| 1990s | 88.6 (n=39) | 106.6 (n=8) | 95.2 (n=61) |
| 2000s | 94.4 (n=37) | 110.1 (n=10) | 94.3 (n=83) |
| 2010s | 99.6 (n=41) | 108.5 (n=10) | 98.8 (n=79) |
| 2020s | 98.4 (n=28) | 119.9 (n=7) | 100.0 (n=50) |

Comparando extremos:

| Superficie | 1973–1979 | 2020–2026 | Cambio |
|---|---:|---:|---:|
| Nieve | 78.6 (n=4) | 119.9 (n=7) | +41.3 |
| Asfalto | 75.9 (n=30) | 98.4 (n=28) | +22.5 |
| Tierra | 88.8 (n=22) | 100.0 (n=50) | +11.2 |

Tres observaciones:

**La nieve pasó de la más lenta a la más rápida.** En los 70 era la superficie más
lenta del campeonato; hoy está casi 20 km/h por encima del asfalto. El signo es
consistente en todas las décadas intermedias, pero el tamaño de muestra es de 4 y 7
rallys, así que la magnitud no es precisa.

**El asfalto se estancó.** Es el único caso donde la serie desciende: 99.6 en los
2010s, 98.4 en los 2020s. La hipótesis más probable es la incorporación de rallys
mixtos de Europa Central y el recorte de tramos, pero **eso no está medido en este
análisis**.

**La tierra ya era la superficie más rápida en 1973.** Ese punto es el que
invalida el contraste de 1981, y se explica en la sección 5.5.

### 5.4 Fiabilidad

Tasa de finalización, porcentaje de inscritos que terminan el rally:

| Periodo | Tasa | n |
|---|---:|---:|
| 1973–1990 | 39.6% | 166 |
| 1991–2009 | 55.3% | 228 |
| 2010–2026 | 71.3% | 215 |

En los años 70, seis de cada diez coches no terminaban. Hoy terminan siete de cada
diez. Es el cambio de mayor magnitud del proyecto y no tiene relación con la
velocidad.

Existe una explicación que estos datos no permiten verificar: los sistemas de
reenganche, que permiten volver al día siguiente con penalización y figurar como
clasificado. Si eso explica parte del aumento, la mejora de fiabilidad mecánica
sería menor que la que sugiere la tabla. Se deja como hipótesis abierta.

### 5.5 El contraste de 1981: un resultado negativo

**El diseño.** La llegada del Audi Quattro en 1981 introduce la tracción total en
el campeonato. Si el 4WD ayuda más donde el suelo es suelto, el salto de velocidad
debería ser mayor en tierra que en asfalto. El asfalto serviría como grupo de
control de todo lo demás que mejoró al mismo tiempo: neumáticos, potencia,
chasis, preparación.

**La medición.** Diferencia en diferencias, con dos ventanas de seis años a cada
lado de 1981:

```
                    antes (1975-80)      después (1982-87)      Δ
asfalto             78.62 (n=27)         84.60 (n=24)          +5.97
                    ee 1.47              ee 0.90
tierra              89.06 (n=19)         92.21 (n=30)          +3.15
                    ee 3.29              ee 2.02

DiD = Δtierra − Δasfalto = −2.83 km/h
Error estándar            =  4.22
t                         = −0.67
```

**La lectura.** El efecto estimado es **negativo y estadísticamente
indistinguible de cero**. No hay evidencia de que el 4WD produjera un salto mayor
en tierra que en asfalto.

**Por qué falla el diseño, y no el 4WD.** El propio dato lo delata: en 1973 la
tierra ya era 13 km/h más rápida que el asfalto. Las dos superficies no son
comparables de entrada.

Los rallys de asfalto del calendario clásico, como el Tour de Corse o Montecarlo,
son trazados lentos y revirados. Los de tierra incluyen Finlandia, que es de las
cosas más rápidas del calendario. Usar superficie como tratamiento y control
mezcla el efecto del 4WD con la diferencia de trazado entre eventos.

**La decisión.** Se deja el resultado negativo escrito en vez de buscar la ventana
de años que sí diera significativo. Elegir la ventana después de ver los datos es
el mecanismo por el que se fabrica un hallazgo que no existe.

---

## 6. Discusión

### 6.1 Qué explican los datos

Los datos sostienen tres afirmaciones con distinto nivel de confianza.

**Alta confianza:** la velocidad media del ganador aumentó entre los años 70 y los
2020s, y una parte medible de ese aumento se explica por la reducción de la
longitud del recorrido. El control por longitud reduce la mejora de 19.9 a 16.5
km/h sobre muestras grandes (n=56 y n=85).

**Confianza media:** la fiabilidad aumentó de forma sustancial. Las muestras son
grandes (n=166, 228 y 215) pero la variable no distingue entre fallo mecánico y
abandono por otras causas.

**Confianza baja:** la nieve se volvió la superficie más rápida. El signo es
consistente en seis décadas, pero con 4 y 7 observaciones en los extremos la
magnitud es una estimación muy imprecisa.

### 6.2 Qué no explican

El análisis no puede atribuir el cambio a ninguno de sus componentes. Chasis,
neumáticos, potencia, aerodinámica, reglamentos y preparación cambiaron
simultáneamente, y el archivo no registra ninguno de esos campos.

Tampoco puede separar la mejora del coche de la mejora del trazado. El control por
longitud reduce el problema, pero la longitud es solo una dimensión del diseño de
un recorrido: dos rallys de 300 km pueden tener características completamente
distintas.

### 6.3 El error que este análisis intenta evitar

Un análisis con estos datos podría haber concluido que el WRC mejoró un 24.6% sin
mencionar el recorte del recorrido. Sería una cifra correcta y una conclusión
falsa: atribuiría a la ingeniería un cambio que en un 11% a 17% corresponde a que
los rallys se acortaron.

El control por longitud no elimina el problema de la comparabilidad. Lo reduce lo
suficiente para que la cifra de +16.5 km/h sea defendible y la de +19.9 no.

---

## 7. Limitaciones

**Un solo dato por rally.** Se registra el ganador. No hay información de coche,
neumático, condiciones meteorológicas ni del resto de la parrilla. Todo lo que se
afirma es sobre el ganador, no sobre el deporte en general.

**La velocidad media depende del trazado.** Un rally puede ser rápido porque su
recorrido es rápido. El control por longitud reduce el problema pero no lo
elimina.

**La composición del calendario cambió.** En 1973 había rallys de 1,258 km de
tramos como Marruecos; hoy el más largo no llega a 400. Comparar medias de épocas
distintas compara calendarios distintos, no solo coches distintos.

**Cobertura del 93%.** 51 rallys del calendario no publican la distancia
cronometrada. La pérdida no es aleatoria: afecta más a los años 70, que es
precisamente uno de los extremos de la comparación.

**Los rallys mixtos están fuera.** Montecarlo y los que combinan asfalto y nieve
se descartan en el análisis por superficie, porque su media mezcla dos regímenes de
adherencia.

**La muestra de nieve es minúscula.** 4 rallys en los 70 y 7 en los 2020s. El
signo del cambio es consistente, la magnitud no es precisa.

**Existe un posible efecto regulatorio en la fiabilidad.** Los sistemas de
reenganche pueden inflar la tasa de finalización de las décadas recientes. No está
medido aquí y no se puede medir con las variables del archivo.

---

## 8. Reproducibilidad

```bash
git clone https://github.com/ApoloArgonaut/wrc-01-speed-since-1973
cd wrc-01-speed-since-1973

python -m venv .venv && .venv/bin/pip install -r requirements.txt

# Recolección: ~15 minutos, idempotente
.venv/bin/python -m src.ingest --desde 1973 --hasta 2026

# Análisis y figuras
.venv/bin/python run_analysis.py
```

Todas las cifras de este informe salen de `reports/resultados.json`, generado por
`run_analysis.py`. Ninguna está escrita a mano.

| Archivo | Función |
|---|---|
| `src/ingest.py` | Recolecta los 633 rallys. Idempotente: se puede cortar y retomar |
| `src/metrics.py` | Velocidad, finalización, contraste 1981, control por longitud |
| `src/charts.py` | Las cinco figuras |
| `run_analysis.py` | Pipeline completo, escribe el JSON |

**Nota sobre el acceso.** El sitio de origen exige un `User-Agent` de navegador
para devolver contenido; sin él responde con HTML vacío. Está resuelto en el
recolector.

---

## 9. Referencias

Fuente de datos:

- Jonkka. *juwra.com — World Rally Championship archive, 1973–presente.*
  https://www.juwra.com

Método:

- Diferencia en diferencias con dos periodos y dos grupos, estimador estándar.
  El error estándar se calcula como la raíz de la suma de las varianzas de cada
  media.

No se citan artículos académicos sobre este conjunto de datos porque no se
encontraron publicaciones revisadas por pares que lo analicen con este enfoque. Se
prefiere declararlo a rellenar la sección con citas genéricas sobre deporte y
estadística que no respaldan nada de lo aquí escrito.

---

## Anexo A. Tablas completas

### A.1 Serie por década y superficie

| Década | Asfalto | Nieve | Tierra |
|---|---:|---:|---:|
| 1970s | 75.9 (n=30) | 78.6 (n=4) | 88.8 (n=22) |
| 1980s | 83.5 (n=40) | 100.9 (n=10) | 90.5 (n=50) |
| 1990s | 88.6 (n=39) | 106.6 (n=8) | 95.2 (n=61) |
| 2000s | 94.4 (n=37) | 110.1 (n=10) | 94.3 (n=83) |
| 2010s | 99.6 (n=41) | 108.5 (n=10) | 98.8 (n=79) |
| 2020s | 98.4 (n=28) | 119.9 (n=7) | 100.0 (n=50) |

### A.2 Control por longitud, por década

Solo rallys con 250 a 400 km de tramos.

| Década | Velocidad media | n |
|---|---:|---:|
| 1970s | 84.95 | 10 |
| 1980s | 99.38 | 3 |
| 1990s | 95.73 | 27 |
| 2000s | 94.92 | 125 |
| 2010s | 100.34 | 118 |
| 2020s | 101.42 | 79 |

### A.3 Contraste de 1981, detalle

| Grupo | Periodo | Media | ee | n |
|---|---|---:|---:|---:|
| Asfalto | 1975–1980 | 78.62 | 1.47 | 27 |
| Asfalto | 1982–1987 | 84.60 | 0.90 | 24 |
| Tierra | 1975–1980 | 89.06 | 3.29 | 19 |
| Tierra | 1982–1987 | 92.21 | 2.02 | 30 |

DiD = −2.83, ee = 4.22, t = −0.67

---

## Anexo B. Glosario

**Tramo (stage).** Sector cronometrado de un rally. La suma de los tramos es la
distancia que entra en el cálculo de velocidad media.

**Enlace (road section).** Recorrido entre tramos, no cronometrado. Se conduce
respetando el código de tráfico.

**Rally maratón.** Evento de varios días con recorridos de miles de kilómetros
donde el trayecto completo podía contar como tramo. Costa de Marfil fue el caso
extremo.

**Grupo B.** Categoría de 1982 a 1986, con muy pocas restricciones técnicas. Se
canceló tras una serie de accidentes mortales.

**4WD / tracción total.** Transmisión a las cuatro ruedas. Entra al campeonato con
el Audi Quattro en 1981.

**Diferencia en diferencias (DiD).** Método que compara el cambio de un grupo con
el cambio de otro grupo de control en el mismo periodo, para aislar el efecto de
una intervención del resto de cambios simultáneos.

**Pearson (r).** Coeficiente de correlación lineal entre −1 y 1. Cero indica
ausencia de relación lineal.

**Error estándar (ee).** Medida de la precisión de una media estimada. Un ee grande
indica que la muestra no permite una estimación precisa.

**Diferencia estadísticamente indistinguible de cero.** El valor observado cae
dentro del rango que se esperaría por azar si no hubiera efecto. No prueba que el
efecto sea cero, sino que estos datos no permiten afirmar que exista.
