import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

# 1. Leer el archivo
df = pd.read_csv("peliculas.csv")

# 2. Extraer y transformar datos
# Nuevo DataFrame solo con titulo, genero y calificacion (más anio para calcular "clasica")
nuevo = df[["titulo", "genero", "calificacion"]].copy()

# Columna clasica: True si se estrenó antes de 1995
nuevo["clasica"] = df["anio"] < 1995

# Columna apreciacion según la calificación
nuevo["apreciacion"] = pd.cut(
    nuevo["calificacion"],
    bins=[0, 3.0, 5.0, 7.0, 8.5, 10.0],
    labels=["Pesima", "Mala", "Regular", "Buena", "Excelente"],
    include_lowest=True,
)

# Exportar el resultado a .csv
nuevo.to_csv("peliculas_procesadas.csv", index=False)

# 3. Analizar datos
promedio = nuevo.groupby("genero")["calificacion"].mean().round(2)
cantidad = nuevo.groupby("genero").size()
print(promedio)
print(cantidad)

# Gráfica: promedio de calificación por género
plt.figure(figsize=(10, 6))
plt.bar(promedio.index, promedio.values)
plt.title("Promedio de calificación por género")
plt.xlabel("Género")
plt.ylabel("Calificación promedio")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.savefig("generosCalificaciones.png")
plt.close()

# Gráfica: cantidad de películas por género
plt.figure(figsize=(10, 6))
plt.bar(cantidad.index, cantidad.values)
plt.title("Cantidad de películas por género")
plt.xlabel("Género")
plt.ylabel("Cantidad de películas")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.savefig("generosCantidad.png")
plt.close()
