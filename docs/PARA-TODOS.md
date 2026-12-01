# 50 años de velocidad en el WRC

## Para quien no quiere leer tablas

Este documento cuenta qué se hizo y qué se encontró, sin tecnicismos. Si algo
tiene un nombre raro, va explicado en el momento. Al final hay un glosario por si
acaso.

---

## De qué va esto

El Campeonato Mundial de Rally se corre desde 1973. Un rally no se corre en un
circuito sino en caminos de verdad: montaña, tierra, nieve, asfalto. Y cada rally
se mide con cronómetro, con tiempos oficiales.

Eso significa que hay un archivo de más de cincuenta años de resultados oficiales
del mismo deporte. Es un material excelente para una pregunta sencilla: ¿qué tanto
más rápido es un rally hoy que hace medio siglo?

La respuesta rápida es 24.6% más rápido. La respuesta interesante es que una parte
de esa mejora no tiene nada que ver con los coches.

---

## Por qué la respuesta rápida está mal

Un rally de 1973 tenía, en promedio, 574 kilómetros de caminos cronometrados. Uno
de 2026 tiene 298.

Los rallys se hicieron casi la mitad de cortos.

Un rally largo es más lento que un rally corto, y no por el coche: los rallys
largos incluyen tramos de resistencia, caminos menos técnicos, más desgaste. Los
cortos concentran lo rápido. Así que comparar un rally de 574 km contra uno de 298
es comparar dos cosas distintas.

Cuando comparo solo rallys de tamaño parecido, entre 250 y 400 kilómetros, la
mejora baja de 19.9 a 16.5 km/hora.

Los 3.4 km/hora de diferencia son el efecto de haber acortado los rallys, no de
haber mejorado los coches.

---

## Lo que sí cambió, y es lo más grande de todo

Hay un dato que me sorprendió más que la velocidad.

**En los años 70, seis de cada diez coches no terminaban un rally.**

Hoy terminan siete de cada diez.

```
1973–1990   terminaban 39.6%
1991–2009   terminaban 55.3%
2010–2026   terminan  71.3%
```

Eso es ingeniería de fiabilidad, y no tiene nada que ver con ir rápido. Es el
cambio más grande del proyecto entero y casi nunca se menciona, porque la gente
habla de velocidad.

Hay una duda honesta que estos datos no resuelven: hoy, si un coche abandona,
puede volver al día siguiente con una penalización y aparece como que terminó.
Antes, un fallo te sacaba definitivamente. Así que parte de esta mejora puede ser
reglamento y no mecánica. No lo puedo separar con esta información, y lo digo
porque es honesto decirlo.

---

## La nieve, que pasó de lenta a rapidísima

En los años 70, la nieve era la superficie más lenta del campeonato: 78.6 km/hora.

Hoy es la más rápida: 119.9 km/hora.

```
Superficie    1973-79        2020-26        cambio
Nieve          78.6           119.9         +41.3
Asfalto        75.9            98.4         +22.5
Tierra         88.8           100.0         +11.2
```

La explicación más razonable es que en nieve la limitación nunca fue el motor. Con
poco agarre, lo que importa son los neumáticos de clavos y la tracción. Si esos dos
avanzaron más que la potencia, la nieve es donde más se nota.

**Pero ojo con esto:** son 4 rallys de nieve en los años 70 y 7 ahora. Con tan
pocos, sé que la dirección del cambio es cierta, pero no puedo defender que sea
exactamente 41 km/hora. Podría ser 30, podría ser 50.

---

## Un experimento que salió mal, y por qué lo publico igual

Esta es la parte que más me costó escribir, y la que más me sirve.

Quería demostrar que la tracción total cambió el rally. La idea era buena: el Audi
Quattro llegó en 1981 y trajo la tracción a las cuatro ruedas. Si eso de verdad
ayuda, debería notarse más donde el suelo está suelto, o sea en tierra, que en
asfalto donde ya había buen agarre.

El asfalto servía de grupo de comparación: todo lo demás que mejoró en esa época
(neumáticos, motores, preparación) afectó a las dos superficies por igual. Si la
tierra subía más que el asfalto, era por el 4WD.

**Los datos no lo respaldan.**

```
              antes 1981    después 1981    diferencia
asfalto       78.62         84.60           +5.97
tierra        89.06         92.21           +3.15

Diferencia entre las dos diferencias: −2.83
```

La tierra subió menos que el asfalto. El efecto sale negativo y está dentro del
margen de error, o sea que no se puede afirmar que exista.

**¿Entonces el 4WD no sirvió?** No. Lo que falla es mi comparación, y el propio
dato lo delata: en 1973, la tierra ya era 13 km/hora más rápida que el asfalto.

Eso pasa porque los rallys de asfalto del calendario clásico, como Montecarlo o el
Tour de Corse, son caminos lentos y con muchas curvas. Y los de tierra incluyen
Finlandia, que es de lo más rápido que hay. No son comparables de entrada.

Usar una superficie como experimento y la otra como control mezcla el efecto del
4WD con la diferencia de trazado entre rallys. Y así no se puede separar nada.

**Lo que pude haber hecho y no hice:** probar ventanas de años distintas hasta
encontrar una donde el resultado saliera significativo. Eso se llama picar, y es
la forma más común de fabricar un hallazgo que no existe. Preferí dejar escrito que
no funcionó.

---

## Cómo lo hice

Los datos salen de `juwra.com`, un archivo independiente del campeonato que
mantiene una persona desde 1973 y que no es sitio oficial de la FIA.

De 682 rallys en los calendarios, conseguí 633. El resto no publica la distancia
cronometrada, y sin eso no hay forma de calcular la velocidad.

De esos 633, descarté 24 con reglas fijadas antes de mirar los resultados:

```
19  por distancia imposible (menos de 50 km o más de 1200)
 5  por velocidad imposible (menos de 40 km/h o más de 160)
```

Los de distancia imposible son casi todos Costa de Marfil, que en los 70 y 80 tenía
ediciones de hasta 5,622 kilómetros cronometrados porque contaba el recorrido
entero como tramo. Son datos reales, no errores, pero comparar eso con un rally de
300 km no mide lo mismo.

Ningún dato se corrigió a mano. Cuando algo no cuadra, se descarta y se dice
cuántos se descartaron.

---

## Lo que no puedo afirmar

Me parece más útil decir esto que esconderlo.

**No puedo decir que los coches de hoy sean mejores.** Mido la velocidad media del
ganador en un rally, que es otra cosa. Un coche puede ser mejor y el rally más
lento por el trazado.

**No puedo decir qué factor pesó más.** Chasis, neumáticos, motores, aerodinámica,
reglamentos: todos cambiaron a la vez y el archivo no registra ninguno. Con estos
datos no se puede aislar.

**No puedo comparar épocas limpiamente.** El calendario cambió. En 1973 había
rallys de 1,258 km de tramos; hoy el más largo no llega a 400. Estoy comparando
calendarios distintos, no solo coches distintos.

**Solo tengo un dato por rally: el ganador.** No hay información de neumáticos, de
condiciones ni del resto de la parrilla. Todo lo que digo es sobre quien ganó.

---

## Por qué este proyecto me sirve

Porque el resultado interesante no es el número grande. Es haber encontrado que el
número grande estaba inflado, y haber podido demostrarlo con el propio archivo.

Un análisis que solo dijera "los rallys son 24.6% más rápidos" sería correcto y
engañoso al mismo tiempo. La parte útil fue descubrir que 3.5 de esos 19.9 km/h
eran el recorrido, y tener los datos para sostenerlo.

Y la segunda parte útil fue el experimento que falló. Publicar que el 4WD no se
puede aislar con estos datos vale más que un resultado forzado, porque cualquiera
que sepa del tema iba a preguntar exactamente eso.

---

## Si quieres verlo por dentro

El código, los datos y las figuras están en el repositorio. El informe técnico
tiene el detalle completo: fórmulas, tamaños de muestra, criterios de descarte y
las tablas por década.

```
INFORME.md    el documento técnico, con todo el método
README.md     el resumen con las figuras
data/         los 633 rallys
src/          el código que lo calcula todo
```

Este documento que estás leyendo es la puerta de entrada. El informe técnico es lo
que hay detrás.
