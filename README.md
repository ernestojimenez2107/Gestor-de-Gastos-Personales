# 💰 Gestor de Gastos Personales

Aplicación de consola desarrollada en **Python** para gestionar gastos personales utilizando **SQLite** como sistema de base de datos.

Este proyecto se ha construido paso a paso desde PyCharm, empezando por un programa sencillo y evolucionando hasta una aplicación capaz de guardar, consultar, resumir y eliminar gastos.

Además, el proyecto está controlado con **Git** y almacenado en **GitHub**.

---

# 📚 Índice

1. [Objetivo del proyecto](#-objetivo-del-proyecto)
2. [Tecnologías utilizadas](#-tecnologías-utilizadas)
3. [Estructura del proyecto](#-estructura-del-proyecto)
4. [Importación de módulos](#1-importación-de-módulos)
5. [Conexión con SQLite](#2-conexión-con-sqlite)
6. [Creación de la tabla](#3-creación-de-la-tabla)
7. [Añadir la columna fecha](#4-añadir-la-columna-fecha)
8. [Funciones](#5-funciones)
9. [Validación de fechas](#6-validación-de-fechas)
10. [Validación del importe](#7-validación-del-importe)
11. [Añadir un gasto](#8-añadir-un-gasto)
12. [INSERT INTO](#9-insert-into)
13. [Ver gastos](#10-ver-gastos)
14. [SELECT](#11-select)
15. [fetchall](#12-fetchall)
16. [Resumen de gastos](#13-resumen-de-gastos)
17. [SUM](#14-sum)
18. [COUNT](#15-count)
19. [GROUP BY](#16-group-by)
20. [Gastos del mes actual](#17-gastos-del-mes-actual)
21. [Eliminar gastos](#18-eliminar-gastos)
22. [DELETE](#19-delete)
23. [commit](#20-commit)
24. [Menú principal](#21-menú-principal)
25. [try y except](#22-try-y-except)
26. [Git y GitHub](#23-git-y-github)
27. [.gitignore](#24-gitignore)
28. [Cómo ejecutar el proyecto](#25-cómo-ejecutar-el-proyecto)
29. [Qué he aprendido](#-qué-he-aprendido)
30. [Próximas mejoras](#-próximas-mejoras)

---

# 🎯 Objetivo del proyecto

El objetivo es crear un gestor de gastos personales que permita registrar los gastos de forma sencilla y que estos permanezcan guardados aunque se cierre el programa.

El programa permite:

- Añadir gastos.
- Guardarlos en una base de datos.
- Ver todos los gastos.
- Calcular el dinero gastado.
- Contar cuántos gastos existen.
- Agrupar gastos por categoría.
- Consultar los gastos del mes actual.
- Eliminar gastos mediante su ID.
- Validar los datos introducidos por el usuario.

---

# 🛠️ Tecnologías utilizadas

## Python

Es el lenguaje utilizado para desarrollar toda la aplicación.

## SQLite

Es la base de datos utilizada para almacenar los gastos.

SQLite es especialmente útil en este proyecto porque no necesita instalar un servidor de base de datos. Todo queda almacenado en un archivo:

```text
gastos.db
```

## PyCharm

IDE utilizado para escribir, ejecutar y depurar el programa.

## Git

Sistema de control de versiones utilizado para guardar cambios del proyecto.

## GitHub

Plataforma utilizada para almacenar el repositorio de forma remota.

---

# 📁 Estructura del proyecto

```text
Gestor de Gastos Personales/
│
├── gestor_gastos.py
├── README.md
├── .gitignore
├── gastos.db
└── .venv/
```

## `gestor_gastos.py`

Es el archivo principal y contiene la aplicación.

## `gastos.db`

Es la base de datos SQLite donde se almacenan los gastos.

## `.gitignore`

Indica a Git qué archivos no debe subir a GitHub.

## `.venv`

Es el entorno virtual de Python utilizado por PyCharm.

---

# 1. Importación de módulos

El programa empieza con:

```python
import sqlite3
from datetime import datetime
```

## `import sqlite3`

```python
import sqlite3
```

Importa el módulo `sqlite3`, que viene incluido en Python.

Gracias a este módulo podemos trabajar con bases de datos SQLite.

Por ejemplo:

```python
conexion = sqlite3.connect("gastos.db")
```

## `from datetime import datetime`

```python
from datetime import datetime
```

Importa `datetime`, que utilizamos para trabajar con fechas.

Por ejemplo:

```python
datetime.now()
```

permite obtener la fecha y hora actuales.

También utilizamos:

```python
datetime.strptime(fecha, "%d/%m/%Y")
```

para comprobar si una fecha introducida por el usuario tiene un formato correcto.

---

# 2. Conexión con SQLite

La conexión se realiza mediante:

```python
conexion = sqlite3.connect("gastos.db")
```

## ¿Qué hace?

`sqlite3.connect()` abre una conexión con la base de datos.

Si `gastos.db` no existe, SQLite lo crea automáticamente.

Por eso, al ejecutar el programa por primera vez aparece:

```text
gastos.db
```

en el proyecto.

---

# 3. Crear el cursor

Después de conectarnos creamos un cursor:

```python
cursor = conexion.cursor()
```

## ¿Qué es un cursor?

El cursor es el objeto que utilizamos para enviar instrucciones SQL a SQLite.

Por ejemplo:

```python
cursor.execute("SELECT * FROM gastos")
```

El método `execute()` ejecuta una instrucción SQL.

La idea general es:

```text
Python
  ↓
cursor.execute()
  ↓
SQLite
  ↓
Base de datos
```

---

# 4. Creación de la tabla

La tabla se crea con:

```python
cursor.execute("""
    CREATE TABLE IF NOT EXISTS gastos (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        fecha TEXT,
        concepto TEXT,
        categoria TEXT,
        importe REAL
    )
""")
```

Aquí aparece SQL dentro de Python.

## `CREATE TABLE`

```sql
CREATE TABLE
```

significa:

> Crear una tabla.

## `IF NOT EXISTS`

```sql
IF NOT EXISTS
```

significa:

> Créala solamente si todavía no existe.

Esto evita que el programa intente crear la misma tabla cada vez que se ejecuta.

---

# 5. Estructura de la tabla

La tabla contiene:

```sql
id INTEGER PRIMARY KEY AUTOINCREMENT,
fecha TEXT,
concepto TEXT,
categoria TEXT,
importe REAL
```

## ID

```sql
id INTEGER PRIMARY KEY AUTOINCREMENT
```

`INTEGER` indica que es un número entero.

`PRIMARY KEY` indica que es el identificador único de cada gasto.

`AUTOINCREMENT` hace que SQLite genere automáticamente los números:

```text
1
2
3
4
...
```

Por eso el usuario no necesita introducir el ID.

---

## Fecha

```sql
fecha TEXT
```

Guarda la fecha como texto.

El programa utiliza el formato:

```text
DD/MM/AAAA
```

Por ejemplo:

```text
16/08/2026
```

---

## Concepto

```sql
concepto TEXT
```

Guarda la descripción del gasto.

Ejemplo:

```text
Supermercado
Netflix
Videojuego
Gasolina
```

---

## Categoría

```sql
categoria TEXT
```

Guarda el tipo de gasto.

Ejemplo:

```text
Comida
Ocio
Transporte
Casa
```

---

## Importe

```sql
importe REAL
```

`REAL` permite almacenar números con decimales.

Por ejemplo:

```text
15.50
80.00
12.99
```

---

# 6. Añadir la columna fecha

Durante el desarrollo, la base de datos ya existía antes de incorporar las fechas.

Para modificar una tabla existente se utiliza:

```sql
ALTER TABLE
```

El programa intenta ejecutar:

```python
try:
    cursor.execute("ALTER TABLE gastos ADD COLUMN fecha TEXT")
    conexion.commit()
except sqlite3.OperationalError:
    pass
```

## `ALTER TABLE`

Sirve para modificar la estructura de una tabla existente.

En este caso:

```sql
ALTER TABLE gastos ADD COLUMN fecha TEXT
```

significa:

> Añade una nueva columna llamada `fecha`.

## ¿Por qué usamos `try` y `except`?

Porque si la columna `fecha` ya existe, SQLite produciría un error.

El programa lo controla y continúa ejecutándose.

---

# 7. Guardar cambios con `commit()`

Después de modificar o insertar datos utilizamos:

```python
conexion.commit()
```

`commit()` confirma los cambios realizados.

Por ejemplo:

```python
cursor.execute("""
    INSERT INTO gastos (...)
    VALUES (...)
""")

conexion.commit()
```

Sin `commit()`, los cambios realizados en la base de datos no quedarían confirmados correctamente.

---

# 8. Funciones

El programa está dividido en funciones.

Por ejemplo:

```python
def añadir_gasto():
```

Una función permite agrupar código que realiza una tarea concreta.

Las principales funciones del proyecto son:

```python
pedir_fecha()
pedir_importe()
añadir_gasto()
ver_gastos()
ver_resumen()
gastos_este_mes()
eliminar_gasto()
```

Esto hace que el programa sea más organizado que escribir todo el código directamente dentro del menú.

---

# 9. Validación de fechas

La función:

```python
def pedir_fecha():
```

pide una fecha al usuario.

El código principal es:

```python
def pedir_fecha():
    while True:
        fecha = input("Fecha (DD/MM/AAAA): ")

        try:
            datetime.strptime(fecha, "%d/%m/%Y")
            return fecha
        except ValueError:
            print("❌ Fecha no válida. Usa el formato DD/MM/AAAA.")
```

## `input()`

```python
fecha = input("Fecha (DD/MM/AAAA): ")
```

`input()` permite recibir información escrita por el usuario.

---

## `while True`

```python
while True:
```

Crea un bucle que continúa hasta que hacemos un `return`.

Esto permite volver a pedir la fecha si el usuario introduce una incorrecta.

---

## `datetime.strptime()`

```python
datetime.strptime(fecha, "%d/%m/%Y")
```

Comprueba que la fecha siga el formato:

```text
%d = día
%m = mes
%Y = año
```

Por ejemplo:

```text
16/08/2026
```

---

# 10. Validación del importe

La función:

```python
def pedir_importe():
```

se encarga de comprobar que el importe sea correcto.

```python
def pedir_importe():
    while True:
        try:
            importe = float(input("Importe: "))

            if importe < 0:
                print("❌ El importe no puede ser negativo.")
            else:
                return importe

        except ValueError:
            print("❌ Introduce un número válido.")
```

## `float()`

```python
float(input("Importe: "))
```

Convierte el texto introducido por el usuario en un número decimal.

Por ejemplo:

```text
"15.50"
```

se convierte en:

```python
15.50
```

---

# 11. Añadir un gasto

La función completa comienza así:

```python
def añadir_gasto():
```

Después solicita los datos:

```python
fecha = pedir_fecha()
concepto = input("Concepto: ")
categoria = input("Categoría: ")
importe = pedir_importe()
```

Aquí se utilizan nuestras funciones de validación para fecha e importe.

---

# 12. `INSERT INTO`

Para guardar el gasto utilizamos:

```python
cursor.execute("""
    INSERT INTO gastos (fecha, concepto, categoria, importe)
    VALUES (?, ?, ?, ?)
""", (fecha, concepto, categoria, importe))
```

## ¿Qué significa `INSERT INTO`?

`INSERT INTO` sirve para insertar un nuevo registro en una tabla.

En este caso:

```sql
INSERT INTO gastos
```

significa:

> Insertar un nuevo gasto en la tabla `gastos`.

---

# 13. Los signos `?`

Tenemos:

```sql
VALUES (?, ?, ?, ?)
```

Los `?` son parámetros.

Los valores reales se pasan después:

```python
(fecha, concepto, categoria, importe)
```

Por ejemplo:

```text
Fecha       → 16/08/2026
Concepto    → Supermercado
Categoría   → Comida
Importe     → 45.50
```

SQLite sustituye los `?` por esos valores.

Esta forma es preferible a construir directamente una cadena SQL con los datos del usuario.

---

# 14. Ver gastos

Para mostrar los gastos utilizamos:

```python
def ver_gastos():
```

Primero hacemos una consulta:

```python
cursor.execute("""
    SELECT id, fecha, concepto, categoria, importe
    FROM gastos
    ORDER BY id
""")
```

---

# 15. `SELECT`

`SELECT` sirve para consultar información.

Por ejemplo:

```sql
SELECT id, fecha, concepto, categoria, importe
FROM gastos
```

significa:

> Obtener esos campos de la tabla `gastos`.

---

# 16. `ORDER BY`

Utilizamos:

```sql
ORDER BY id
```

para ordenar los resultados por ID.

Así aparecen:

```text
ID 1
ID 2
ID 3
ID 4
```

---

# 17. `fetchall()`

Después de ejecutar el `SELECT`:

```python
gastos = cursor.fetchall()
```

`fetchall()` obtiene todos los resultados de la consulta.

Por ejemplo, puede devolver:

```python
[
    (1, "16/08/2026", "Pizza", "Comida", 15.0),
    (2, "16/08/2026", "Netflix", "Ocio", 12.99)
]
```

Después podemos recorrerlos:

```python
for gasto in gastos:
```

---

# 18. Mostrar los resultados

Utilizamos un `for`:

```python
for gasto in gastos:
    print(
        f"ID: {gasto[0]} | "
        f"Fecha: {gasto[1]} | "
        f"{gasto[2]} | "
        f"{gasto[3]} | "
        f"{gasto[4]:.2f} €"
    )
```

Cada posición representa una columna:

```text
gasto[0] → ID
gasto[1] → Fecha
gasto[2] → Concepto
gasto[3] → Categoría
gasto[4] → Importe
```

---

# 19. `f-strings`

En el `print()` utilizamos:

```python
f"ID: {gasto[0]}"
```

Las `f-strings` permiten introducir variables directamente dentro de un texto.

También utilizamos:

```python
f"{gasto[4]:.2f} €"
```

`.2f` significa que queremos mostrar dos decimales.

Por ejemplo:

```text
80
```

se muestra como:

```text
80.00 €
```

---

# 20. Resumen de gastos

La función:

```python
def ver_resumen():
```

calcula diferentes estadísticas.

---

# 21. `SUM()`

Para calcular el total:

```python
cursor.execute("SELECT SUM(importe) FROM gastos")
```

`SUM()` suma los valores de una columna.

Por ejemplo:

```text
15
20
30
```

produce:

```text
65
```

---

# 22. `fetchone()`

Después utilizamos:

```python
resultado = cursor.fetchone()
```

`fetchone()` obtiene un único resultado.

Por ejemplo:

```python
(65.0,)
```

Después podemos obtener el valor mediante:

```python
resultado[0]
```

---

# 23. `COUNT()`

Para contar los gastos:

```python
cursor.execute("SELECT COUNT(*) FROM gastos")
```

`COUNT()` cuenta registros.

Por ejemplo, si tenemos:

```text
ID 1
ID 2
ID 3
```

el resultado será:

```text
3
```

---

# 24. `GROUP BY`

Una de las consultas SQL más importantes del proyecto es:

```sql
SELECT categoria, SUM(importe)
FROM gastos
GROUP BY categoria
ORDER BY SUM(importe) DESC
```

## ¿Qué hace?

Agrupa los gastos por categoría.

Por ejemplo:

```text
Comida
Comida
Ocio
Ocio
```

se puede convertir en:

```text
Comida → 100 €
Ocio   → 50 €
```

`GROUP BY categoria` agrupa los registros que tienen la misma categoría.

---

# 25. `ORDER BY ... DESC`

Utilizamos:

```sql
ORDER BY SUM(importe) DESC
```

`DESC` significa descendente.

Por eso las categorías con mayor gasto aparecen primero.

---

# 26. Gastos del mes actual

La función:

```python
def gastos_este_mes():
```

permite consultar únicamente los gastos del mes actual.

Primero obtenemos el mes actual:

```python
mes_actual = datetime.now().strftime("%m/%Y")
```

`strftime()` convierte la fecha en texto con el formato indicado.

Por ejemplo:

```text
08/2026
```

---

# 27. `substr()`

Para buscar el mes dentro de una fecha utilizamos:

```sql
WHERE substr(fecha, 4, 7) = ?
```

Si la fecha es:

```text
16/08/2026
```

la parte:

```text
08/2026
```

corresponde al mes y año.

Así podemos comparar el gasto con el mes actual.

---

# 28. Eliminar un gasto

La función:

```python
def eliminar_gasto():
```

permite introducir el ID:

```python
id_gasto = int(
    input("Introduce el ID del gasto que quieres eliminar: ")
)
```

Después buscamos el gasto antes de borrarlo:

```python
cursor.execute(
    "SELECT id, fecha, concepto, categoria, importe "
    "FROM gastos WHERE id = ?",
    (id_gasto,)
)
```

---

# 29. `DELETE`

Para eliminar el gasto utilizamos:

```python
cursor.execute(
    "DELETE FROM gastos WHERE id = ?",
    (id_gasto,)
)
```

`DELETE` elimina registros de una tabla.

La condición:

```sql
WHERE id = ?
```

hace que solamente se elimine el gasto cuyo ID coincida.

Por ejemplo:

```sql
DELETE FROM gastos
WHERE id = 3
```

eliminaría únicamente el gasto con ID 3.

---

# 30. Confirmación antes de eliminar

Antes de ejecutar `DELETE`, el programa pregunta:

```python
confirmacion = input(
    "¿Seguro que quieres eliminarlo? (s/n): "
).lower()
```

Después:

```python
if confirmacion == "s":
```

solo se elimina si el usuario confirma.

Esto reduce el riesgo de borrar un gasto accidentalmente.

---

# 31. `try` y `except`

El programa utiliza `try` y `except` para controlar errores.

Por ejemplo:

```python
try:
    importe = float(input("Importe: "))
except ValueError:
    print("❌ Introduce un número válido.")
```

Si el usuario escribe:

```text
hola
```

Python no puede convertirlo a `float`.

En lugar de que el programa se cierre con un error, se ejecuta:

```python
except ValueError:
```

y se muestra un mensaje.

Esto hace que la aplicación sea más robusta.

---

# 32. Menú principal

El programa utiliza:

```python
while True:
```

para mantener el menú funcionando.

El menú es:

```text
===== GESTOR DE GASTOS =====
1. Añadir gasto
2. Ver gastos
3. Ver resumen
4. Gastos de este mes
5. Eliminar gasto
6. Salir
```

El usuario introduce una opción:

```python
opcion = input("Elige una opción: ")
```

Después utilizamos:

```python
if opcion == "1":
    añadir_gasto()

elif opcion == "2":
    ver_gastos()

elif opcion == "3":
    ver_resumen()

elif opcion == "4":
    gastos_este_mes()

elif opcion == "5":
    eliminar_gasto()

elif opcion == "6":
    ...
```

Cada opción llama a una función diferente.

---

# 33. Salir del programa

Cuando el usuario selecciona `6`:

```python
conexion.close()
break
```

## `conexion.close()`

Cierra la conexión con SQLite.

## `break`

Rompe el:

```python
while True
```

y termina el programa.

---

# 34. Flujo completo del programa

El funcionamiento general es:

```text
                    ┌─────────────────┐
                    │     Python      │
                    │   gestor_       │
                    │   gastos.py     │
                    └────────┬────────┘
                             │
                             ▼
                    ┌─────────────────┐
                    │    sqlite3      │
                    │     cursor      │
                    └────────┬────────┘
                             │
                             ▼
                    ┌─────────────────┐
                    │    SQLite       │
                    │    gastos.db    │
                    └─────────────────┘
```

Cuando añadimos un gasto:

```text
Usuario
   ↓
input()
   ↓
Validación
   ↓
INSERT INTO
   ↓
commit()
   ↓
gastos.db
```

Cuando vemos los gastos:

```text
Usuario
   ↓
SELECT
   ↓
fetchall()
   ↓
Python
   ↓
print()
```

Cuando eliminamos:

```text
Usuario introduce ID
        ↓
SELECT para comprobar
        ↓
Confirmación
        ↓
DELETE
        ↓
commit()
```

---

# 35. Git y GitHub

Una vez que el programa funcionaba, se añadió control de versiones.

Git permite guardar diferentes versiones del proyecto.

El proyecto se conectó con un repositorio de GitHub.

---

# 36. Primer commit

El primer commit se realizó con:

```text
Primer commit - gestor de gastos
```

Un `commit` representa una versión guardada del proyecto.

El flujo es:

```text
Cambios
   ↓
Commit
   ↓
Versión guardada
```

---

# 37. Push

Después del commit se realizó un `push`.

`push` significa enviar los commits del repositorio local a GitHub.

El flujo es:

```text
PyCharm
   ↓
Git local
   ↓
git push
   ↓
GitHub
```

---

# 38. Ramas `main` y `master`

Durante la configuración del repositorio aparecieron dos ramas:

```text
main
master
```

Una rama es una línea independiente de desarrollo dentro de Git.

El proyecto comenzó trabajando con `master`, mientras que GitHub también tenía una rama `main`.

El objetivo final es utilizar `main` como rama principal del proyecto para mantener una estructura estándar.

---

# 39. `.gitignore`

Se creó un archivo:

```text
.gitignore
```

con:

```text
gastos.db
.venv/
.idea/
__pycache__/
*.pyc
```

Esto indica a Git que ignore esos archivos y carpetas.

## ¿Por qué ignorar `gastos.db`?

Porque contiene los gastos personales introducidos en la aplicación.

No queremos publicar esos datos en GitHub.

## ¿Por qué ignorar `.venv`?

Porque es el entorno virtual local de Python y no es necesario subirlo.

## ¿Por qué ignorar `.idea`?

Porque contiene configuración específica de PyCharm.

---

# 40. Estado actual del proyecto

Actualmente el programa permite:

```text
✅ Añadir gastos
✅ Guardar gastos en SQLite
✅ Ver gastos
✅ Calcular el total
✅ Contar gastos
✅ Agrupar por categoría
✅ Consultar gastos del mes
✅ Eliminar gastos
✅ Validar fechas
✅ Validar importes
✅ Confirmar eliminaciones
✅ Mantener los datos después de cerrar el programa
✅ Controlar versiones con Git
✅ Subir el proyecto a GitHub
```

---

# 🧠 Qué he aprendido

Este proyecto ha servido para aprender conceptos fundamentales de programación.

## Python

- Variables.
- `if`, `elif`, `else`.
- `while`.
- `for`.
- Funciones.
- Parámetros.
- `return`.
- `input()`.
- `print()`.
- `try` y `except`.
- Conversión de tipos.
- `f-strings`.
- Importación de módulos.

## Bases de datos

- Qué es una base de datos.
- Qué es SQLite.
- Qué es una tabla.
- Qué es un registro.
- Qué es una columna.
- Qué es una clave primaria.
- Qué es un cursor.
- Cómo conectar Python con SQLite.

## SQL

- `CREATE TABLE`
- `INSERT INTO`
- `SELECT`
- `DELETE`
- `ALTER TABLE`
- `WHERE`
- `ORDER BY`
- `GROUP BY`
- `SUM()`
- `COUNT()`
- `substr()`

## Git y GitHub

- Crear un repositorio.
- Inicializar Git.
- Crear commits.
- Hacer push.
- Trabajar con ramas.
- Utilizar `.gitignore`.
- Conectar un proyecto local con GitHub.

---

# 🔮 Próximas mejoras

El proyecto todavía puede crecer mucho.

Algunas mejoras posibles son:

- ✏️ Editar gastos existentes.
- 🔎 Buscar gastos por concepto.
- 🔎 Filtrar por categoría.
- 📅 Seleccionar cualquier mes.
- 📊 Crear gráficas.
- 📈 Comparar diferentes meses.
- 💰 Crear un presupuesto mensual.
- ⚠️ Avisar al superar el presupuesto.
- 💳 Añadir método de pago.
- 🖥️ Crear una interfaz gráfica.
- 🌐 Crear una versión web.
- 🔐 Añadir usuarios.
- 📱 Crear una versión para móvil.

---

# ▶️ Cómo ejecutar el proyecto

## Requisitos

Tener instalado:

- Python 3
- PyCharm

SQLite ya está incluido en Python mediante:

```python
import sqlite3
```

## Ejecución

Abrir el proyecto en PyCharm y ejecutar:

```text
gestor_gastos.py
```

El archivo:

```text
gastos.db
```

se crea automáticamente si no existe.

---

# 📌 Estado del proyecto

**🟢 Proyecto funcional y en desarrollo.**

El proyecto comenzó como un gestor de gastos sencillo y ha evolucionado hasta convertirse en una aplicación de consola con persistencia de datos, consultas SQL, validación de información, estadísticas básicas, eliminación de registros y control de versiones mediante Git y GitHub.

La intención es continuar ampliándolo para convertirlo progresivamente en una aplicación más completa y profesional.
