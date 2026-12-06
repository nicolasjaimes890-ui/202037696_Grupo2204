# Tarea 5 — Lenguajes Interpretados

Proyecto individual de integración modular. UNAD, curso 202037696.
Autor: Hollman Nicolás Jiménez Jaimes. Grupo 2204.

## Módulos
- `control_gas.py`: simulación de dosificación de presión (Tarea 2).
- `registros_sdm630.py`: consulta de registros didácticos (Tarea 3).
- `presion_hidraulica.py`: registro y optimización (Tarea 4).
- `main.py`: demostración integrada.
- `benchmark.py`: medición de CPU reproducible.
- `test_proyecto.py`: pruebas unitarias.

## Ejecución
Requiere Python 3, sin dependencias externas.

```sh
python main.py
python -m unittest -v
python benchmark.py
```

Los módulos se reconstruyeron a partir de los informes anteriores. Los
umbrales son académicos. No se conecta hardware ni se valida seguridad
industrial. El módulo hidráulico conserva un umbral único, no una banda
de histéresis real. Los tiempos dependen del entorno de ejecución.
