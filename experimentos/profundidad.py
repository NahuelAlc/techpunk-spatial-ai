"""E01. Localización en profundidad de un plano frontal con píxeles de fondo."""
from random import Random
from statistics import mean, median
import csv
import sys


def escena(rng, distancia, fondo, n=100):
    """Metros. Máscara de n píxeles con fracción conocida de observaciones del fondo."""
    valores = [rng.gauss(distancia, 0.015) for _ in range(n - round(n * fondo))]
    valores.extend(rng.gauss(distancia + 0.8, 0.025) for _ in range(n - len(valores)))
    rng.shuffle(valores)
    return valores


def medir(semilla=42, repeticiones=100):
    rng = Random(semilla)
    for fondo in (0, 0.05, 0.15, 0.30, 0.50, 0.60):
        errores = {"media": [], "mediana": []}
        for _ in range(repeticiones):
            distancia = rng.uniform(0.5, 3.0)
            pixeles = escena(rng, distancia, fondo)
            for nombre, estimador in (("media", mean), ("mediana", median)):
                errores[nombre].append(abs(estimador(pixeles) - distancia) * 1000)
        yield (semilla, repeticiones, round(fondo * 100),
               round(mean(errores["media"]), 3), round(mean(errores["mediana"]), 3))


if __name__ == "__main__":
    salida = csv.writer(sys.stdout, lineterminator="\n")
    salida.writerow(["semilla", "escenas", "fondo_pct", "mae_media_mm", "mae_mediana_mm"])
    salida.writerows(medir())
