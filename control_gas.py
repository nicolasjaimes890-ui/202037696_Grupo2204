"""Simulación académica de dosificación de presión."""


def controlar_presion(presion):
    """Simular hasta diez lecturas; no controla hardware real."""
    historial = []
    for _ in range(10):
        if presion >= 6.0:
            historial.append((presion, 'Abortar'))
            break
        if presion > 4.5:
            accion, cambio = 'Abrir escape', -0.8
        elif presion >= 2.0:
            accion, cambio = 'Flujo normal', 0.1
        else:
            accion, cambio = 'Inyectar gas', 0.5
        historial.append((presion, accion))
        presion = round(presion + cambio, 4)
    return historial
