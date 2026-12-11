"""Compara los resultados entregados (resultados/ y contraste.csv) con una ejecución nueva.
Uso (desde 05-evaluacion-accesibilidad): python scripts/comparar.py resultados-nuevos
"""
import json, sys, pathlib
try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

NUEVO = pathlib.Path(sys.argv[1])
BASE = pathlib.Path(__file__).resolve().parent.parent
pares = [(BASE / "resultados" / f, NUEVO / f) for f in
         ["teclado-resultados.json", "axe-resultados.json", "objetivos-tactiles.json", "escala-texto.json"]]
pares.append((BASE.parent / "02-evaluacion-heuristica" / "evidencia" / "voz-resultados.json", NUEVO / "voz-resultados.json"))
for viejo, nuevo in pares:
    if not nuevo.exists():
        print(f"FALTA     {nuevo.name}"); continue
    a = json.loads(viejo.read_text(encoding="utf-8")); b = json.loads(nuevo.read_text(encoding="utf-8"))
    if a == b:
        print(f"IGUAL     {nuevo.name}")
    else:
        dif = [k for k in set(a) | set(b) if a.get(k) != b.get(k)] if isinstance(a, dict) else ["contenido"]
        print(f"DISTINTO  {nuevo.name}: {', '.join(sorted(dif))}")
c_old = (BASE / "contraste.csv").read_text(encoding="utf-8").splitlines()
c_new_p = NUEVO / "contraste.csv"
if c_new_p.exists():
    print("IGUAL     contraste.csv" if c_old == c_new_p.read_text(encoding="utf-8").splitlines() else "DISTINTO  contraste.csv")
else:
    print("FALTA     contraste.csv (ejecute scripts/contraste.py)")
