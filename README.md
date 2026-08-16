# 💰 Gestor de Gastos Personales

Aplicación de consola desarrollada en **Python** para gestionar gastos personales utilizando **SQLite** como base de datos.

Este proyecto se ha realizado paso a paso con el objetivo de aprender Python, bases de datos, SQL y control de versiones con Git y GitHub.

---

## 📌 Descripción

El programa permite registrar y gestionar gastos personales desde una interfaz de consola.

Cada gasto contiene:

- ID
- Fecha
- Concepto
- Categoría
- Importe

Los datos se almacenan de forma permanente en una base de datos SQLite llamada `gastos.db`.

---

## 🛠️ Tecnologías utilizadas

- Python 3
- SQLite
- PyCharm
- Git
- GitHub

No se utilizan librerías externas para la funcionalidad principal del programa.

Los módulos utilizados son:

```python
import sqlite3
from datetime import datetime
