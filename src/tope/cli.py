"""Comando `tope evaluar <caso.json>`."""

import json
import sys

from tope.regla import evaluar


def main(argv: list[str] | None = None) -> int:
    args = sys.argv[1:] if argv is None else argv
    if len(args) != 2 or args[0] != "evaluar":
        print("uso: tope evaluar <caso.json>", file=sys.stderr)
        return 2

    with open(args[1], encoding="utf-8") as archivo:
        caso = json.load(archivo)

    # Solo se usa la parte "entrada"; "esperado" se ignora.
    resultado = evaluar(caso["entrada"])
    print(json.dumps(resultado))  # última línea de la salida
    return 0


if __name__ == "__main__":
    sys.exit(main())
