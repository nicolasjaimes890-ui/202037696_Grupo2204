"""Mapa didáctico de registros del analizador SDM630."""

POWER_SDM = {
    '0x00': {'phase': 'L1', 'data_format': 'Float32',
             'alarm_threshold': 250.0},
    '0x06': {'phase': 'L1', 'data_format': 'Float32',
             'alarm_threshold': 100.0},
    '0x46': {'phase': 'System', 'data_format': 'Float32',
             'alarm_threshold': 52.0},
}
NOMBRES = {
    'VOLTAJE L1': '0x00', 'VOLTAJE L1-N': '0x00',
    'CORRIENTE L1': '0x06', 'FRECUENCIA DE RED': '0x46',
}


def consultar_registro(entrada):
    """Consultar sin generar KeyError para entradas desconocidas."""
    entrada = entrada.strip()
    direccion = NOMBRES.get(entrada.upper(), entrada.lower())
    return POWER_SDM.get(direccion)
