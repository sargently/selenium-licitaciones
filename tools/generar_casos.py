"""Genera docs/CASOS_DE_PRUEBA.md (formato de la Tabla 5 del material de clase)
a partir de reports/junit.xml, con el resultado REAL de la última ejecución.

Uso:  python tools/generar_casos.py
"""
import re
import xml.etree.ElementTree as ET
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HU = {"hu01": ("HU-01", "Inicio de sesión", "Alta"), "hu02": ("HU-02", "Registrar licitación", "Alta"),
      "hu03": ("HU-03", "Listar y buscar", "Media"), "hu04": ("HU-04", "Editar y flujo de estados", "Alta"),
      "hu05": ("HU-05", "Eliminar y cerrar sesión", "Media")}


def tipo(nombre):
    n = nombre.lower()
    if "ncf_formato" in n:
        return "Negativa / Equivalencia"
    if "limites" in n:
        return "Límites"
    if "negativo" in n:
        return "Negativa"
    return "Camino feliz"


def main():
    raiz = ET.parse(ROOT / "reports" / "junit.xml").getroot()
    casos = []
    for tc in raiz.iter("testcase"):
        base = tc.get("name")
        hu = re.search(r"test_(hu0\d)", base).group(1)
        estado = "Pasó"
        if tc.find("failure") is not None or tc.find("error") is not None:
            estado = "No pasó"
        elif tc.find("skipped") is not None:
            estado = "Omitido"
        casos.append((hu, base, tipo(base), estado, float(tc.get("time", 0))))
    casos.sort(key=lambda c: (c[0], c[1]))

    total = len(casos)
    paso = sum(1 for c in casos if c[3] == "Pasó")
    lineas = [
        "# Casos de prueba ejecutados (generado automáticamente)",
        "",
        f"Fecha de ejecución: {date.today().isoformat()} · Ingeniero de prueba: Gabriela Ramírez · Herramienta: Selenium WebDriver + pytest",
        "",
        f"**Resumen:** {paso} de {total} casos pasaron ({paso / total:.0%}).",
        "",
        "| Cód. | Historia | Prioridad | Tipo de prueba | Caso (script) | Resultado real | Tiempo (s) |",
        "|---|---|---|---|---|---|---|",
    ]
    for i, (hu, nombre, t, est, seg) in enumerate(casos, 1):
        cod, desc, prio = HU[hu]
        lineas.append(f"| CP{i:03d} | {cod} {desc} | {prio} | {t} | `{nombre}` | {est} | {seg:.1f} |")
    lineas += ["", "Cada caso tiene su captura automática en `reports/screenshots/` (prefijo PASS_ / FAIL_) y está incrustada en `reports/reporte.html`."]
    (ROOT / "docs" / "CASOS_DE_PRUEBA.md").write_text("\n".join(lineas), encoding="utf-8")
    print(f"Generado docs/CASOS_DE_PRUEBA.md: {paso}/{total} pasaron")


if __name__ == "__main__":
    main()
