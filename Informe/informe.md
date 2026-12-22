# Informe — Puntos e histogramas: el piloto Express (Práctica 4b-bis)

**Para:** Gerencia de RetailAndina S.A. · **De:** Equipo de Business Intelligence · **Fecha:** 22/12/2026

**Github:** https://github.com/Jeriel2/lab4b-bis-puntos-histogramas.git
## Resumen ejecutivo

Las ventas diarias del piloto tienen una mediana de 1.732 USD y muestran dos concentraciones: días laborables y fines de semana. La mediana de fin de semana (2.471 USD) supera a la laborable (1.574 USD) en 897 USD (57 %). Antes de escalar el formato, gerencia debe planificar ambos tipos de día por separado y revisar los días atípicos, en especial la venta de 320 USD en El Batán.

## 1. Datos y verificación

| Verificación | Resultado |
|---|---|
| Registros totales | 120 |
| Tiendas | 4 (Cumbayá, El Batán, El Inca, Samborondón) |
| Días por tienda | 30 |
| Días laborables | 80 registros |
| Días de fin de semana | 40 registros |
| Valores faltantes | 0 |

Las cifras cierran: 4 × 30 = 120 y 80 + 40 = 120. Como todas las tiendas tienen la misma cobertura, sus resultados se pueden comparar sin que una pese más por tener más días registrados.

## 2. Tabla resumen

### Por tienda

| Tienda | n | Media (USD) | Mediana (USD) | Desv. est. (USD) | Mín. (USD) | Máx. (USD) |
|---|---:|---:|---:|---:|---:|---:|
| Samborondón | 30 | 2.115,3 | 1.858,0 | 547,5 | 1.566 | 3.781 |
| Cumbayá | 30 | 1.999,3 | 1.780,0 | 456,5 | 1.445 | 2.738 |
| El Inca | 30 | 1.789,0 | 1.589,5 | 440,4 | 1.274 | 2.558 |
| El Batán | 30 | 1.569,7 | 1.482,0 | 503,4 | 320 | 2.472 |

### Por tipo de día

| Tipo de día | n | Media (USD) | Mediana (USD) | Desv. est. (USD) | Mín. (USD) | Máx. (USD) |
|---|---:|---:|---:|---:|---:|---:|
| Laborable | 80 | 1.583,1 | 1.573,5 | 242,7 | 1.025 | 2.534 |
| Fin de semana | 40 | 2.438,8 | 2.470,5 | 473,3 | 320 | 3.781 |
| **Todos** | 120 | 1.868,3 | 1.731,5 | 525,9 | 320 | 3.781 |

Samborondón tiene la mediana más alta (1.858 USD). Las medianas de laborable y fin de semana se separan en 897 USD. La mediana es más estable que la media, porque los valores extremos casi no la mueven.

## 3. Gráfico de puntos

![Puntos por tienda](figuras/puntos_ventas_tienda.png)

Las medianas van de 1.858 USD (Samborondón) a 1.482 USD (El Batán). Las tiendas se superponen bastante. Se separan del resto el mínimo de El Batán (320 USD) y los máximos de Samborondón (3.377 y 3.781 USD).

![Puntos por tipo de día](figuras/puntos_ventas_tipo_dia.png)

Los colores muestran que los fines de semana suelen estar arriba (mediana 2.471 USD) y los laborables abajo (1.574 USD). Esta diferencia aparece en las cuatro tiendas. El punto de 320 USD es un fin de semana, por lo que rompe claramente el patrón.

## 4. Histogramas y elección de intervalos

![10 intervalos](figuras/hist_bins10.png)
![20 intervalos](figuras/hist_bins20.png)
![40 intervalos](figuras/hist_bins40.png)

| Bins | Lectura | Problema |
|---:|---|---|
| 10 | Forma general, con un pico de 42 días y otro de 25 | Intervalos anchos (346 USD) que ocultan detalles |
| 20 | Dos concentraciones claras, con picos de 26 y 15 días | Quedan algunos intervalos vacíos en los extremos |
| 40 | Máximo detalle (87 USD por intervalo) | Muchos huecos y subidas y bajadas que dificultan la lectura |

**Bins elegidos:** 20 · **Justificación con conteos:** muestran un pico de 26 días (aprox. 1.530–1.700 USD), una baja a 4 días y un segundo pico de 15 días (aprox. 2.400–2.570 USD), sin tanto ruido como con 40.

La media es 1.868 USD y la mediana 1.732 USD. La media es mayor porque las ventas altas, sobre todo de fines de semana, la desplazan hacia arriba.

## 5. Histograma por tipo de día

![Histograma por tipo de día](figuras/hist_por_tipo_dia.png)

Los laborables forman un grupo concentrado alrededor de 1.574 USD (desviación de 243 USD). Los fines de semana se centran cerca de 2.471 USD y son más variables (473 USD). Por tanto, las dos concentraciones del histograma general se deben principalmente a la mezcla de dos grupos distintos.

## 6. Días atípicos

| Fecha | Día | Tienda | Tipo de día | Ventas (USD) | Explicación plausible (por confirmar) |
|---|---|---|---|---:|---|
| 15/11/2026 | Domingo | El Batán | Fin de semana | 320 | Cierre parcial o error de registro (solo 8 clientes) |
| 21/11/2026 | Sábado | Samborondón | Fin de semana | 3.781 | Promoción o evento en la zona (103 clientes) |
| 06/11/2026 | Viernes | Cumbayá | Laborable | 2.534 | Promoción o aniversario de la tienda |

El valor de 2.534 USD parece normal en el total, porque se acerca a la mediana de fin de semana. Sin embargo, es atípico entre los laborables, cuya mediana es 1.574 USD.

## 7. Interpretación para gerencia

Las ventas dependen mucho del tipo de día: el fin de semana la mediana sube 897 USD. Se deben ajustar el inventario y el personal a cada caso. Antes de escalar el formato, conviene confirmar qué ocurrió en los días atípicos y no usarlos como referencia de un día normal. El piloto cubre solo 30 días, así que no permite evaluar cambios por temporada.

## Checklist antes de entregar

- [x] Las verificaciones cierran en 120, 30 por tienda y 80/40 por tipo.
- [x] La tabla resumen tiene n, media, mediana, desviación, mínimo y máximo.
- [x] Los puntos muestran **una observación por día**, no promedios.
- [x] El jitter es pequeño y no inventa categorías.
- [x] Los tres histogramas usan los mismos límites.
- [x] Los bins elegidos están justificados con los conteos.
- [x] El histograma por tipo de día usa los mismos bins y escala en ambos paneles.
- [x] Hay tres días atípicos con fecha y explicación plausible.
- [x] Cada gráfico tiene 2–3 líneas de interpretación con cifras.
- [x] El código corre desde la raíz del repositorio y guarda los gráficos en `figuras/`.