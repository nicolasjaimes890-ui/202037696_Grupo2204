"""Demostración integrada de los tres módulos."""

from control_gas import controlar_presion
from presion_hidraulica import optimizado
from registros_sdm630 import consultar_registro


def main():
    """Ejecutar ejemplos independientes de simulación."""
    print('Control de gas:', controlar_presion(1.5))
    print('Registro SDM630:', consultar_registro('VOLTAJE L1'))
    historial = []
    for lectura in (4.9, 5.0, 5.1):
        _, alerta = optimizado(historial, lectura)
        print(f'{lectura} bar: {alerta}')


if __name__ == '__main__':
    main()
