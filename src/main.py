"""
main.py - VERSION CON ERRORES INTENCIONALES

Reto de Semana 16:
Corrige este archivo para preparar la entrega final del proyecto.
Debes generar:
- resultados/reporte_final.txt
- resultados/resumen_por_finca.csv

Errores intencionales sugeridos:
1. Ruta incorrecta del archivo CSV.
2. Nombre de columna incorrecto.
3. Carpeta de salida mal nombrada.
4. No se crea la carpeta de resultados si no existe.
5. El nombre del reporte final no coincide con lo solicitado.
"""
from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_FILE = BASE_DIR / "datos" / "produccion_final.csv"  # ERROR: revisa la carpeta real
OUTPUT_DIR = BASE_DIR / "resultado"                     # ERROR: revisa el nombre esperado


def cargar_datos():
    """Carga el archivo CSV principal."""
    df = pd.read_csv(DATA_FILE)
    return df


def generar_resumen(df):
    """Genera resumen por finca y producto."""
    resumen = (
        df.groupby(["finca", "producto"])["cantidad"]  # ERROR: revisa las columnas reales
        .agg(total_produccion="sum", promedio_produccion="mean", registros="count")
        .reset_index()
    )
    return resumen


def construir_reporte(df, resumen):
    """Construye el texto del reporte final."""
    total_general = df["cantidad"].sum()  # ERROR: revisa el nombre real de la columna
    finca_top = resumen.sort_values("total_produccion", ascending=False).iloc[0]

    lineas = []
    lineas.append("REPORTE FINAL DE PRODUCCION RURAL")
    lineas.append("----------------------------------")
    lineas.append(f"Registros analizados: {len(df)}")
    lineas.append(f"Total general producido: {round(total_general, 2)}")
    lineas.append("")
    lineas.append("Mayor resultado por finca y producto:")
    lineas.append(f"Finca: {finca_top['finca']}")
    lineas.append(f"Producto: {finca_top['producto']}")
    lineas.append(f"Total: {round(finca_top['total_produccion'], 2)}")
    return "\n".join(lineas)


def guardar_resultados(resumen, reporte):
    """Guarda el resumen y el reporte."""
    resumen.to_csv(OUTPUT_DIR / "resumen_finca.csv", index=False)  # ERROR: nombre esperado distinto
    with open(OUTPUT_DIR / "reporte.txt", "w", encoding="utf-8") as archivo:  # ERROR: nombre esperado distinto
        archivo.write(reporte)


def main():
    df = cargar_datos()
    resumen = generar_resumen(df)
    reporte = construir_reporte(df, resumen)
    guardar_resultados(resumen, reporte)
    print(reporte)
    print("\nEntrega final generada.")


if __name__ == "__main__":
    main()
