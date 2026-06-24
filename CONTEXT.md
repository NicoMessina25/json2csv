# CONTEXT

Este archivo preserva las metareglas de creación del proyecto y debe reiterarse al iniciar cada nueva secuencia de construcción.

## Estado actual del proyecto

Proyecto: `json2csv`

Objetivo funcional:

* Conversión de contenido JSON a CSV.
* Conversión de archivos JSON a archivos CSV.
* Disponibilidad como biblioteca Python y como CLI.
* Arquitectura separando lógica de dominio y presentación.

Implementación actual:

* Paquete principal: `json2csv`
* Clase principal: `JsonToCsvConverter`
* CLI principal: `json2csv`
* Excepción base: `Json2CsvError`

Modelo de datos actual:

* `ConversionOptions`

  * `delimiter`
  * `input_encoding`
  * `output_encoding`

* `ConversionRequest`

  * `source`
  * `destination`
  * `options`

Restricciones funcionales actuales:

* El JSON de entrada debe ser un arreglo de objetos.
* Si la raíz del JSON no es una lista se debe lanzar `ConversionRuntimeError`.
* Si la lista contiene elementos que no son objetos se debe lanzar `ConversionRuntimeError`.
* El delimitador CSV debe ser un único carácter.

## Reglas base de construcción

* Python objetivo: `3.13`.
* Implementación sobre un esqueleto de proyecto estilo cookiecutter.
* Crear dos directorios adicionales en la estructura: `script/` y `ejemplos/`.
* El contenido de `script/` y `ejemplos/` no debe incluirse en el workflow de validación de push.
* Preservar este archivo `CONTEXT.md` en el repositorio.
* Generar un `README.md` básico y mantenerlo actualizado con cada push exitoso para reflejar las funciones disponibles.
* Generar un `CHANGELOG.md` y mantenerlo actualizado con cada push exitoso para trazabilidad.
* Registrar en `STORIES.md` todos los requerimientos y peticiones que produzcan un nuevo push, indicando el timestamp de ingreso.
* Agregar licencia MIT.
* Generar documentación automáticamente con `pdoc` o `sphinx`.
* Comenzar con versión `1.0 build 000`.
* Cada push exitoso aumenta en `1` el número de build y debe actualizarse en `README.md` y `CHANGELOG.md`.

## Requisitos de validación y CI

Se debe crear y mantener actualizado un workflow de validación que ejecute:

* `ruff`
* `black`
* Validación PEP8
* Validación PEP257
* `mypy`
* `pyright`
* `pytest`
* Cobertura mínima del `80%`
* `bandit`
* No usar `trufflehog`
* Generación automática de documentación
* Mantener `requirements.txt` actualizado
* Automatizar workflow completo de GitHub Actions para CI/CD

## Reglas de diseño e implementación

* Separar lógica de dominio y lógica de presentación.
* Usar programación orientada a objetos.
* Utilizar tipado estático estricto compatible con `mypy --strict` y `pyright strict`.
* Gestionar excepciones de dominio mediante excepciones específicas.
* Optimizar por simplicidad, mantenibilidad y performance.
* Permitir uso como paquete Python instalable.
* Mantener compatibilidad con Python 3.13.

## Validaciones obligatorias antes de cada commit/push

* Analizar impacto de cada cambio.
* Revisar consistencia entre CLI, modelos, excepciones y lógica de dominio.
* Ejecutar localmente las mismas herramientas definidas en CI.
* Verificar que la cobertura continúe siendo igual o superior al 80%.
* Actualizar README, CHANGELOG y STORIES cuando corresponda.
* Verificar que pyright y mypy no introduzcan tipos Unknown, Any innecesarios o incompatibilidades de tipado.
* Verificar que las modificaciones mantengan consistencia con la funcionalidad JSON → CSV.
