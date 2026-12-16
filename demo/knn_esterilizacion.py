"""
Demostración educativa de K-Nearest Neighbors (KNN)
para clasificar la carga de trabajo de una central de esterilización.

IMPORTANTE:
- Los datos son ficticios y solo sirven para aprender.
- No usar para tomar decisiones clínicas ni de personal reales.
- KNN utiliza distancia euclídea sobre variables normalizadas.
"""

import csv
from pathlib import Path
from collections import Counter

import numpy as np
import matplotlib.pyplot as plt

CARPETA = Path(__file__).parent
ARCHIVO_DATOS = CARPETA / "datos_esterilizacion.csv"
CARPETA_IMAGENES = CARPETA / "imagenes"
CARPETA_IMAGENES.mkdir(exist_ok=True)

# El orden de las cinco variables debe mantenerse siempre:
# 1. cajas recibidas
# 2. personal disponible
# 3. horas disponibles
# 4. cajas pendientes
# 5. equipos disponibles

def cargar_datos():
    X = []
    y = []

    with ARCHIVO_DATOS.open("r", encoding="utf-8-sig", newline="") as archivo:
        lector = csv.DictReader(archivo)
        for fila in lector:
            X.append([
                float(fila["cajas_recibidas"]),
                float(fila["personal_disponible"]),
                float(fila["horas_disponibles"]),
                float(fila["cajas_pendientes"]),
                float(fila["equipos_disponibles"])
            ])
            y.append(fila["nivel_carga"])

    return np.array(X, dtype=float), np.array(y)


def distancia_euclidea(a, b):
    """Distancia euclídea entre dos vectores."""
    suma = 0
    for ai, bi in zip(a, b):
        suma += (ai - bi) ** 2
    return np.sqrt(suma)


def normalizar_entrenamiento(X):
    """Estandariza cada variable para que las escalas sean comparables."""
    medias = X.mean(axis=0)
    desviaciones = X.std(axis=0)
    desviaciones[desviaciones == 0] = 1
    X_normalizado = (X - medias) / desviaciones
    return X_normalizado, medias, desviaciones


def knn_clasificar(x_nuevo, X_normalizado, y, medias, desviaciones, k=3):
    x_nuevo = np.array(x_nuevo, dtype=float)
    x_nuevo_norm = (x_nuevo - medias) / desviaciones

    distancias = np.array([
        distancia_euclidea(x_nuevo_norm, fila)
        for fila in X_normalizado
    ])

    indices = np.argsort(distancias)[:k]
    etiquetas_vecinas = y[indices]
    recuento = Counter(etiquetas_vecinas)
    prediccion = recuento.most_common(1)[0][0]

    return prediccion, distancias, indices, etiquetas_vecinas


# 1. Cargar los ejemplos históricos simulados
X_train, y_train = cargar_datos()

# 2. Normalizar los datos de entrenamiento
X_train_norm, medias, desviaciones = normalizar_entrenamiento(X_train)

# 3. Nueva jornada que queremos clasificar:
# 110 cajas recibidas, 5 personas, 7 horas,
# 35 cajas pendientes y 3 equipos disponibles.
jornada_nueva = [110, 5, 7, 35, 3]

# 4. Aplicar KNN con los 3 vecinos más cercanos
K = 3
resultado, distancias, indices, etiquetas = knn_clasificar(
    jornada_nueva, X_train_norm, y_train, medias, desviaciones, k=K
)

print("=== DEMOSTRACIÓN KNN: CENTRAL DE ESTERILIZACIÓN ===")
print("Jornada nueva:", jornada_nueva)
print("Orden: cajas recibidas, personal, horas, cajas pendientes, equipos")
print(f"Nivel de carga estimado: {resultado}")
print(f"Los {K} vecinos más cercanos son:")

for posicion, indice in enumerate(indices, start=1):
    print(
        f"{posicion}. Caso {indice + 1}: "
        f"distancia={distancias[indice]:.3f}, "
        f"nivel={y_train[indice]}"
    )

# 5. Gráfica de distancias de la nueva jornada a todos los casos
plt.figure(figsize=(9, 5))
colores = ["tab:blue" if i not in indices else "tab:orange"
           for i in range(len(distancias))]
plt.bar(range(1, len(distancias) + 1), distancias, color=colores)
plt.xlabel("Caso histórico simulado")
plt.ylabel("Distancia euclídea normalizada")
plt.title("Distancia entre la jornada nueva y los casos históricos")
plt.xticks(range(1, len(distancias) + 1))
plt.legend(handles=[
    plt.Rectangle((0, 0), 1, 1, color="tab:blue", label="Otros casos"),
    plt.Rectangle((0, 0), 1, 1, color="tab:orange", label="3 vecinos más cercanos")
])
plt.tight_layout()
plt.savefig(CARPETA_IMAGENES / "vecinos_knn.png", dpi=160)
plt.show()

# 6. Gráfica sencilla de las dos primeras variables (solo ilustrativa).
# La clasificación real utiliza las cinco variables normalizadas.
plt.figure(figsize=(8, 5))
niveles = {"Baja": "tab:green", "Media": "tab:orange", "Alta": "tab:red"}
for nivel in ["Baja", "Media", "Alta"]:
    mascara = y_train == nivel
    plt.scatter(
        X_train[mascara, 0], X_train[mascara, 1],
        label=f"Carga {nivel.lower()}",
        s=65
    )
plt.scatter(
    jornada_nueva[0], jornada_nueva[1],
    marker="*", s=220, color="black", label="Jornada nueva"
)
plt.xlabel("Cajas de instrumental recibidas")
plt.ylabel("Personal disponible")
plt.title("Ejemplos de jornadas según su nivel de carga")
plt.legend()
plt.tight_layout()
plt.savefig(CARPETA_IMAGENES / "clasificacion_carga.png", dpi=160)
plt.show()

print("\\nGráficas guardadas en la carpeta 'imagenes'.")
