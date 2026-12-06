"""Registro de presión y comparación de algoritmos."""


def original(historial, lectura):
    """Reconstrucción de la versión con copia de lista."""
    historial = historial + [lectura]
    alerta = 'Presion alta' if lectura > 5.0 else 'Presion normal'
    return historial, alerta


def optimizado(historial, lectura):
    """Agregar una lectura sin copiar el historial."""
    historial.append(lectura)
    alerta = 'Presion alta' if lectura > 5.0 else 'Presion normal'
    return historial, alerta
