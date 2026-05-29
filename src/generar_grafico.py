"""
generar_grafico.py - VERSION CON ERRORES INTENCIONALES

Este script debe crear un grafico para comunicar resultados.
Debes corregirlo para que lea el resumen correcto y guarde:
- resultados/grafico_produccion.png
"""
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

BASE_DIR = Path(__file__).resolve().parent.parent
RESUMEN_FILE = BASE_DIR / "resultados" / "resumen_finca.csv"  # ERROR: el archivo esperado tiene otro nombre
GRAFICO_FILE = BASE_DIR / "resultados" / "grafico.png"        # ERROR: el nombre esperado es otro


def main():
    df = pd.read_csv(RESUMEN_FILE)
    por_finca = df.groupby("finca")["total"].sum().sort_values(ascending=False)  # ERROR: columna incorrecta

    plt.figure(figsize=(10, 6))
    por_finca.plot(kind="bar")
    plt.title("Produccion total por finca")
    plt.xlabel("Finca")
    plt.ylabel("Produccion total")
    plt.tight_layout()
    plt.savefig(GRAFICO_FILE)
    print("Grafico generado en:", GRAFICO_FILE)


if __name__ == "__main__":
    main()
