import numpy as np
import matplotlib.pyplot as plt
import csv


archivo_entrada = "equiposChampions.csv"


equipos = []
paises = []

with open(archivo_entrada, "r", encoding="utf-8-sig") as archivo:
    lector = csv.reader(archivo)
    encabezado = next(lector)

    for fila in lector:
        equipos.append(fila[0])
        paises.append(fila[1])


datos = np.genfromtxt(
    archivo_entrada,
    delimiter=",",
    skip_header=1,
    usecols=(2, 3, 4, 5, 6),
    dtype=float
)


datos = np.atleast_2d(datos)


ganados = datos[:, 0]
empatados = datos[:, 1]
perdidos = datos[:, 2]
goles_favor = datos[:, 3]
goles_contra = datos[:, 4]


puntos = (ganados * 3) + (empatados * 1)


diferencia_goles = goles_favor - goles_contra

# 4. Guardar los resultados en un nuevo archivo CSV
archivo_salida = "tabla_posiciones_salida.csv"

with open(archivo_salida, "w", newline="", encoding="utf-8") as archivo:
    escritor = csv.writer(archivo)

    escritor.writerow([
        "Equipo",
        "Pais",
        "Ganados",
        "Empatados",
        "Perdidos",
        "Goles_Favor",
        "Goles_Contra",
        "Puntos",
        "Diferencia_Goles"
    ])

    for i in range(len(equipos)):
        escritor.writerow([
            equipos[i],
            paises[i],
            int(ganados[i]),
            int(empatados[i]),
            int(perdidos[i]),
            int(goles_favor[i]),
            int(goles_contra[i]),
            int(puntos[i]),
            int(diferencia_goles[i])
        ])

print("Tabla de posiciones creada correctamente.")

# 5. Crear la grafica de barras
plt.figure(figsize=(14, 7))

plt.bar(equipos, puntos)

plt.title("Puntos obtenidos por los equipos de la Champions League")
plt.xlabel("Equipos")
plt.ylabel("Puntos obtenidos")

plt.xticks(rotation=75, ha="right")
plt.tight_layout()

# Guardar la grafica
plt.savefig("grafica_champions.png", dpi=300)

plt.show()

print("Grafica creada correctamente.")
