"""Corre todos los casos contra la regla y compara con "esperado"."""
import glob, json, sys
sys.path.insert(0, "src")
from tope.regla import evaluar

fallos = 0
for ruta in sorted(glob.glob("casos*/*.json")):
    caso = json.load(open(ruta, encoding="utf-8"))
    obtenido = evaluar(caso["entrada"])
    ok = obtenido == caso["esperado"]
    fallos += not ok
    print("OK  " if ok else "FAIL", ruta)
print(f"\n{fallos} fallo(s)")
sys.exit(1 if fallos else 0)
