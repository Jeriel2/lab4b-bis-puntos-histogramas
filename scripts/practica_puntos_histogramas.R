# Práctica guiada 4b-bis (R)
# Ejecutar desde la raíz del repositorio:
#   Rscript scripts/practica_puntos_histogramas.R
library(ggplot2)
library(dplyr)

AZUL <- "#205080"
ORO <- "#8a6d1f"
dir.create("figuras", showWarnings = FALSE)

guardar <- function(p, nombre, width = 7, height = 4) {
  ggsave(file.path("figuras", paste0(nombre, ".png")), p,
         width = width, height = height, dpi = 150, bg = "white")
}

# 1. Carga
ventas <- read.csv("data/ventas_express.csv", encoding = "UTF-8")
print(dim(ventas))
str(ventas)
print(head(ventas))

# 2. Tablas resumen
resumir <- function(datos) {
  datos |>
    summarise(n = n(), media = mean(ventas), mediana = median(ventas),
              desv = sd(ventas), minimo = min(ventas), maximo = max(ventas)) |>
    arrange(desc(mediana))
}
resumen_tienda <- ventas |> group_by(tienda) |> resumir()
resumen_tipo <- ventas |> group_by(tipo_dia) |> resumir()
print(resumen_tienda)
print(resumen_tipo)
stopifnot(nrow(ventas) == 120, all(resumen_tienda$n == 30),
          sum(ventas$tipo_dia == "Laborable") == 80,
          sum(ventas$tipo_dia == "Fin de semana") == 40)

ventas <- ventas |>
  mutate(tienda = factor(tienda, levels = resumen_tienda$tienda),
         tipo_dia = factor(tipo_dia, levels = c("Laborable", "Fin de semana")))
colores <- c("Laborable" = AZUL, "Fin de semana" = ORO)

# 3. Puntos por tienda con mediana (jitter reproducible)
set.seed(7)
ventas$x <- as.numeric(ventas$tienda) + runif(nrow(ventas), -0.16, 0.16)
medianas <- data.frame(pos = seq_len(nrow(resumen_tienda)),
                       mediana = resumen_tienda$mediana)

base_puntos <- ggplot(ventas, aes(x = x, y = ventas)) +
  scale_x_continuous(breaks = medianas$pos, labels = levels(ventas$tienda)) +
  coord_cartesian(ylim = c(0, 4000)) +
  labs(x = "Tienda", y = "Ventas diarias (USD)") +
  theme_minimal()

p <- base_puntos +
  geom_point(color = AZUL, alpha = 0.65, size = 2) +
  geom_segment(data = medianas,
               aes(x = pos - 0.25, xend = pos + 0.25,
                   y = mediana, yend = mediana, color = "Mediana"),
               linewidth = 1.2) +
  scale_color_manual(name = NULL, values = c("Mediana" = ORO)) +
  labs(title = "Ventas diarias por tienda, piloto express (30 días)")
guardar(p, "puntos_ventas_tienda")

# 4. Puntos por tipo de día
p <- base_puntos +
  geom_point(aes(color = tipo_dia), alpha = 0.65, size = 2) +
  scale_color_manual(name = "Tipo de día", values = colores) +
  labs(title = "Ventas diarias por tienda y tipo de día")
guardar(p, "puntos_ventas_tipo_dia")

# 5 y 6. Histogramas con los mismos límites
cortes <- function(b) seq(min(ventas$ventas), max(ventas$ventas), length.out = b + 1)

histograma <- function(b) {
  ggplot(ventas, aes(x = ventas)) +
    geom_histogram(breaks = cortes(b), closed = "left",
                   fill = AZUL, color = "white") +
    coord_cartesian(xlim = c(0, 4000)) +
    labs(title = paste0("Distribución de ventas diarias (", b, " intervalos)"),
         x = "Ventas diarias (USD)", y = "Días") +
    theme_minimal()
}
guardar(histograma(10), "hist_bins10")
guardar(histograma(40), "hist_bins40")

lineas <- data.frame(medida = c("Media", "Mediana"),
                     valor = c(mean(ventas$ventas), median(ventas$ventas)))
lineas$etiqueta <- sprintf("%s: %.0f USD", lineas$medida, lineas$valor)
p <- histograma(20) +
  geom_vline(data = lineas,
             aes(xintercept = valor, color = etiqueta, linetype = etiqueta),
             linewidth = 0.9) +
  scale_color_manual(name = NULL, values = setNames(c(ORO, "black"), lineas$etiqueta)) +
  scale_linetype_manual(name = NULL, values = setNames(c("solid", "dashed"), lineas$etiqueta))
guardar(p, "hist_bins20")

# 7. Histograma por tipo de día (dos paneles, misma escala)
mediana_tipo <- ventas |> group_by(tipo_dia) |> summarise(mediana = median(ventas))
p <- histograma(20) +
  aes(fill = tipo_dia) +
  facet_wrap(~ tipo_dia, ncol = 2) +
  geom_vline(data = mediana_tipo, aes(xintercept = mediana), linetype = "dashed") +
  labs(title = "Ventas diarias por tipo de día (20 intervalos)")
# La capa del histograma tenía un relleno fijo: se reemplaza para colorear por grupo
p$layers[[1]] <- geom_histogram(breaks = cortes(20), closed = "left",
                                color = "white", show.legend = FALSE)
p <- p + scale_fill_manual(values = colores)
guardar(p, "hist_por_tipo_dia", width = 12)

# 8. Verificación final
for (b in c(10, 20, 40)) {
  conteos <- hist(ventas$ventas, breaks = cortes(b), right = FALSE,
                  include.lowest = TRUE, plot = FALSE)$counts
  cat(b, "intervalos:", conteos, "\n")
}
columnas <- c("fecha", "tienda", "ventas")
cat("3 más bajos:\n")
print(head(ventas[order(ventas$ventas), columnas], 3))
cat("3 más altos:\n")
print(head(ventas[order(-ventas$ventas), columnas], 3))

nombres <- c("puntos_ventas_tienda", "puntos_ventas_tipo_dia", "hist_bins10",
             "hist_bins40", "hist_bins20", "hist_por_tipo_dia")
stopifnot(all(file.exists(file.path("figuras", paste0(nombres, ".png")))))
cat("Listo: 6 gráficos en figuras/\n")
