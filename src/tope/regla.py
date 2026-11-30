"""Lógica pura de R9, sin entrada/salida, para poder probarla aparte."""

MOTIVO = "R9"


def a_minutos(hora: str) -> int:
    """Convierte "HH:MM" en minutos desde las 00:00."""
    horas, minutos = hora.split(":")
    return int(horas) * 60 + int(minutos)


def minutos_de_franjas(franjas: list[dict]) -> int:
    """Suma la duración, en minutos, de todas las franjas."""
    return sum(a_minutos(f["fin"]) - a_minutos(f["inicio"]) for f in franjas)


def evaluar(entrada: dict) -> dict:
    """Aplica R9 y devuelve el resultado en el formato del contrato."""
    total = minutos_de_franjas(entrada["pedida"]["franjas"])
    for inscripcion in entrada["inscripciones"]:
        if inscripcion["estado"] == "activa":
            total += minutos_de_franjas(inscripcion["franjas"])

    # Se compara en minutos: así 19:30-21:00 cuenta 90 y no se pierde nada.
    if total > entrada["tope_horas"] * 60:
        return {"resultado": "rechazada", "motivo": MOTIVO}
    return {"resultado": "aceptada"}
