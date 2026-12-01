# 50 años de velocidad en el WRC

Analicé 633 rallys del campeonato del mundo entre 1973 y 2026 para ver cuánto se
aceleró el deporte de verdad, y cuánto del cambio es en realidad que los rallys
se hicieron más cortos.

Los datos salen de [juwra.com](https://www.juwra.com), un archivo independiente
del WRC. No hay cifras estimadas a mano ni datos generados.

## Por qué me interesó

El rally se corre sobre caminos públicos en vez de un circuito. Eso deja medio
siglo de tiempos oficiales medidos sobre terrenos que no se pueden reproducir en
un laboratorio, y no conozco otro deporte con ese tipo de registro.

Compararlos es más difícil de lo que parece. Un rally de 1973 tenía 574 km
cronometrados de media; uno de 2026 tiene 298. Los coches cambiaron de motor, de
neumáticos y de reglamento varias veces. La era del Grupo B se canceló en 1986
después de varios accidentes mortales, y con ella desapareció el coche más rápido
que el campeonato tuvo.

Con ese panorama, cualquiera puede afirmar que los rallys de hoy son más rápidos
y nadie tiene cómo discutirlo. Pero si el número sube 25%, vale la pena saber
cuánto de ese 25% es velocidad y cuánto es que el recorrido se acortó.

## La pregunta

La principal era cuánto más rápido es un rally hoy que en 1973, y si eso aguanta
al controlar por la longitud del recorrido.

De ahí salieron tres más. En qué superficie se notó más el cambio, si cambió algo
además de la velocidad, y si la llegada del 4WD en 1981 fue la causa del salto de
los ochenta.

## Los datos

| | |
|---|---|
| Fuente | juwra.com, archivo independiente del WRC |
| Periodo | 1973 a 2026 |
| Rallys recolectados | 633 de 682 en calendario (93%) |
| Rallys que pasan el control de calidad | 609 |
| Variables | superficie, km cronometrados, inscritos, finalizados, tiempo del ganador |

De cada rally guardo lo mínimo verificable. La velocidad media es distancia entre
tiempo, sin ajustes. La superficie no la clasifiqué yo: el archivo la publica en
la ficha de cada rally y la usé tal cual, porque una clasificación propia habría
metido mi criterio dentro del resultado.

## Los resultados

### La velocidad subió 24.6%, pero una parte de eso es el calendario

![Evolución de la velocidad media](reports/figures/01-serie-temporal.png)

El ganador promedia 101.1 km/h entre 2020 y 2026, contra 81.2 km/h entre 1973 y
1979. Son 19.9 km/h de diferencia.

El caso es que los rallys también se acortaron, de 574 km de tramos en los setenta
a 298 en los veinte, y la longitud tiene relación negativa con la velocidad media
(Pearson −0.368): a más kilómetros cronometrados, menor promedio.

![Distancia de tramos por década](reports/figures/04-distancia.png)

Si comparo solo rallys de longitud parecida, entre 250 y 400 km de tramos, la
mejora baja a 16.5 km/h. Son 3.5 km/h de los 19.9, o sea que cerca de una sexta
parte del cambio es el recorte del recorrido y no el coche.

Una regresión que controla la longitud de otra forma, con el año como variable y
los kilómetros cronometrados como covariable, da 17.7 km/h. Los dos métodos no
coinciden al decimal, y no deberían: el primero restringe la muestra a una banda
donde solo quedan 10 rallys de los setenta, el segundo usa los 141 de los dos
extremos. Lo que ambos dicen es que el efecto del calendario está entre el 11% y
el 17% del cambio total, no un tercio.

![Velocidad frente a distancia](reports/figures/05-velocidad-vs-distancia.png)

### En nieve el salto fue casi el triple que en tierra

![Brecha entre superficies](reports/figures/03-brecha-superficie.png)

| Superficie | 1973–1979 | 2020–2026 | Cambio |
|---|---:|---:|---:|
| Nieve | 78.6 km/h (n=4) | 119.9 km/h (n=7) | +41.3 |
| Asfalto | 75.9 km/h (n=30) | 98.4 km/h (n=28) | +22.5 |
| Tierra | 88.7 km/h (n=22) | 100.0 km/h (n=50) | +11.2 |

En los setenta la superficie más lenta del campeonato era el asfalto, con la nieve
segunda a 2.7 km/h de diferencia. La tierra ya era la más rápida. Cincuenta años
después el orden se invirtió: la nieve es la más rápida, casi 20 km/h por encima
del asfalto, que quedó última.

Lo interesante es que el cambio no vino de que la nieve fuera lenta antes, sino de
que mejoró 3.7 veces más que la tierra. En nieve el motor nunca fue el límite, así
que una mejora de 41 km/h apunta a neumáticos de clavos y tracción más que a
potencia, que es lo que sí habría movido el asfalto.

Dicho eso, revisando qué rallys son, el tamaño de muestra es peor de lo que
parece: los cuatro de los setenta son el de Suecia, y de los siete de hoy seis son
el de Suecia y uno el Arctic Rally de Finlandia. Es un rally, no una superficie.
La magnitud no se defiende; lo único que se sostiene es la dirección del cambio.

### La fiabilidad se multiplicó

Porcentaje de inscritos que terminan el rally:

```
1973–1990   39.6%   (n=166)
1991–2009   55.3%   (n=228)
2010–2026   71.3%   (n=215)
```

En los setenta seis de cada diez coches no terminaban. Hoy terminan siete de cada
diez. Es el cambio más grande del proyecto y no tiene nada que ver con la
velocidad; es ingeniería de fiabilidad.

## La hipótesis del 4WD no se sostuvo

Mi plan original era usar la llegada del Audi Quattro en 1981 como experimento
natural. Si la tracción total ayuda más donde el suelo está suelto, el salto de
velocidad debería haber sido mayor en tierra que en asfalto, y el asfalto servía
de control para todo lo demás que mejoró al mismo tiempo.

![Antes y después de 1981](reports/figures/02-antes-despues-1981.png)

Los datos no lo respaldan.

```
asfalto  1975-80: 78.62 (n=27)  →  1982-87: 84.60 (n=24)   Δ = +5.97
tierra   1975-80: 89.06 (n=19)  →  1982-87: 92.21 (n=30)   Δ = +3.15
DiD (tierra − asfalto) = −2.83 km/h   (ee 4.22, t = −0.67)
```

El efecto sale negativo y estadísticamente indistinguible de cero. Mirando el dato
con más cuidado se entiende por qué: entre 1973 y 1979 la tierra ya era 12.8 km/h
más rápida que el asfalto. Las dos superficies no son comparables de entrada. Los
rallys de asfalto del calendario clásico, como el Tour de Corse o Montecarlo, son
trazados lentos y revirados, mientras que los de tierra incluyen Finlandia, que es
de las cosas más rápidas del calendario. Usarlas como grupo de tratamiento y
control no identifica nada.

Dejé el resultado negativo escrito en vez de buscar el corte de años que sí diera
significativo. Escoger la ventana después de ver los datos es la forma más fácil
de fabricar un hallazgo que no existe.

## Cómo lo hice

El archivo publica una página por temporada con el calendario, y una ficha por
rally con la superficie, los kilómetros cronometrados y el conteo de inscritos y
finalizados. Recorro las temporadas una por una, leo esas fichas y guardo solo los
campos que el análisis necesita.

Tomé dos decisiones que conviene dejar dichas. Cada fila conserva la referencia del
rally del que salió, para poder auditarla después. Y el recolector es idempotente:
si se corta a la mitad, al volver a arrancar retoma donde quedó sin duplicar filas.

De los 633 rallys, 609 pasan el filtro y 24 se descartan con el motivo registrado:

```
distancia_imposible    19   (menos de 50 km o más de 1200 km de tramos)
velocidad_imposible     5   (fuera del rango físico 40–160 km/h)
superficie_desconocida  0
```

No corregí ninguna fila a mano. Se descarta y se reporta el descarte.

### Para reproducirlo

```bash
python -m venv .venv && .venv/bin/pip install -r requirements.txt
.venv/bin/python -m src.ingest --desde 1973 --hasta 2026   # ~15 min, idempotente
.venv/bin/python run_analysis.py                            # figuras + reports/resultados.json
```

Todas las cifras de este documento salen de `reports/resultados.json`, que genera
`run_analysis.py`. Ninguna está escrita a mano.

### Qué hay en cada archivo

| Archivo | Qué hace |
|---|---|
| `src/ingest.py` | Recolecta los 633 rallys. Idempotente |
| `src/metrics.py` | Velocidad, tasa de finalización, contraste 1981, control por longitud |
| `src/charts.py` | Las cinco figuras |
| `run_analysis.py` | Pipeline completo, escribe `reports/resultados.json` |

## Limitaciones

Solo tengo un dato por rally, el del ganador. No hay información de coche,
neumático ni condiciones, así que todo lo que digo es sobre el ganador y no sobre
la parrilla.

La velocidad media también depende del trazado y no solo del coche. Un rally
puede ser rápido porque su recorrido es rápido. El control por longitud reduce el
problema pero no lo elimina, porque sigo sin controlar el diseño del recorrido.

La composición del calendario cambió demasiado. En 1973 había rallys de 1,258 km
de tramos como Marruecos, y hoy el más largo no llega a 400. Comparar medias de
épocas distintas es comparar calendarios distintos.

La cobertura es del 93%. De 682 rallys en los calendarios recolecté 633; el resto
no publica la distancia cronometrada. La diferencia varía por año: en 1973 entraron
11 de 13 y en 2024 entraron los 13.

Los rallys mixtos quedan fuera del análisis por superficie. Montecarlo y los que
combinan asfalto y nieve se descartan en ese corte porque su media mezcla dos
regímenes de adherencia distintos.

La nieve tiene muestra pequeña, 4 y 7 rallys. El signo del cambio es consistente,
la magnitud no es precisa.

Excluí los rallys maratón. Costa de Marfil entre 1976 y 1985 tuvo entre 4,000 y
5,622 km cronometrados sin tramos, porque contaba el recorrido entero. Son datos
reales y no errores, pero comparar su media con la de un rally de 300 km no mide
lo mismo. Están entre las 19 filas descartadas por distancia.

## Lo que estos datos no permiten afirmar

Que el 4WD causara el aumento de velocidad. El contraste de 1981 no lo identifica
y está reportado como resultado negativo.

Que los coches de hoy sean mejores que los de 1973. Mido velocidad media del
ganador en un rally, que es otra cosa.

Que la nieve sea la superficie más rápida del WRC en general. Ahí no hay una
muestra de nieve: hay un rally. Los cuatro de los setenta son el de Suecia, y de
los siete de hoy seis son el de Suecia y uno el Arctic Rally de Finlandia. Lo que
mide esa fila de la tabla es cómo cambió un rally sueco, no cómo cambió la nieve.

## Documentación

Este repositorio tiene cuatro documentos, en dos niveles de profundidad y dos idiomas.

**Para leer el resultado sin tecnicismos**

| | |
|---|---|
| [Para todos](docs/PARA-TODOS.md) | Español. Qué se hizo, qué se encontró y qué no se puede afirmar |
| [For everyone](docs/FOR-EVERYONE.md) | English. The same, in plain language |

**Para revisar el método**

| | |
|---|---|
| [Informe técnico](docs/INFORME.md) | Español. Proceso completo, control de calidad, tablas y glosario |
| [Technical report](docs/REPORT.md) | English. Same content, written in English |

El README que estás leyendo es la portada. El informe técnico es el cuerpo: entra en las decisiones de método, los 24 registros descartados con su motivo, y las limitaciones una por una.

## Fuente y licencia

`juwra.com` es un archivo independiente del WRC que mantiene Jonkka desde 1973.
No es un sitio oficial de la FIA. Los datos se extraen de páginas HTML públicas,
sin API, y cada fila guarda la URL del rally del que salió.

El código es MIT. Los datos pertenecen a su fuente; este repositorio publica el
conjunto derivado con la atribución correspondiente.
