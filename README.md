# json2csv

`json2csv` es un paquete para convertir archivos JSON a CSV.
Proyecto de prueba para realizar el TP N°5 de la materia Calidad de Software - UFASTA - Mar del Plata.

Copyright (C) Nicolás Messina 2026

Este programa se encuentra bajo una Licencia Creative Commons Atribución-NoComercial 4.0 Internacional.
Permite: compartir, adaptar y modificar sin fines comerciales, citando al autor.

## Estado

* Versión: `1.0 build 000`
* Python: `3.13`
* Licencia: `MIT`

## Funciones disponibles

* Conversión de JSON a CSV en memoria.
* Conversión de archivos JSON a archivos CSV.
* Soporte para delimitadores CSV configurables.
* CLI separada de la lógica del dominio.
* Validaciones, tipado estático, pruebas e integración continua.

## Estructura

```text
src/        paquete Python
tests/      pruebas automáticas
docs/       documentación base y salida generada
script/     utilidades auxiliares fuera del alcance del workflow
ejemplos/   ejemplos fuera del alcance del workflow
```

## Uso rápido

```bash
python3.13 -m venv .venv313
source .venv313/bin/activate
python -m pip install -r requirements.txt
python -m pip install -e .

json2csv ejemplos/sample.json --output output.csv
```

### Uso con delimitador personalizado

```bash
json2csv ejemplos/sample.json \
    --output output.csv \
    --delimiter ";"
```

## Calidad local

```bash
.venv313/bin/python -m pip install -r requirements.txt
.venv313/bin/python -m pip install -e .
.venv313/bin/python -m ruff check src tests
.venv313/bin/python -m black --check src tests
.venv313/bin/python -m mypy src tests
.venv313/bin/python -m pyright src tests
.venv313/bin/python -m pytest --cov=src/json2csv --cov-fail-under=80
.venv313/bin/python -m bandit -r src
```

## Formato esperado de entrada

El archivo JSON debe contener un arreglo de objetos:

```json
[
  {
    "name": "Ada",
    "role": "Engineer"
  },
  {
    "name": "Grace",
    "role": "Scientist"
  }
]
```

El resultado generado será:

```csv
name,role
Ada,Engineer
Grace,Scientist
```

## Documentación

```bash
.venv313/bin/python -m pdoc --output-directory docs/site src/json2csv
```
