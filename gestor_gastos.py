import sqlite3
from datetime import datetime


# =========================
# CONEXIÓN CON LA BASE DE DATOS
# =========================

conexion = sqlite3.connect("gastos.db")
cursor = conexion.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS gastos (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        fecha TEXT,
        concepto TEXT,
        categoria TEXT,
        importe REAL
    )
""")

# Añadir la columna fecha si la base de datos ya existía
try:
    cursor.execute("ALTER TABLE gastos ADD COLUMN fecha TEXT")
    conexion.commit()
except sqlite3.OperationalError:
    pass


# =========================
# FUNCIONES
# =========================

def pedir_fecha():
    while True:
        fecha = input("Fecha (DD/MM/AAAA): ")

        try:
            datetime.strptime(fecha, "%d/%m/%Y")
            return fecha
        except ValueError:
            print("Fecha no válida. Usa el formato DD/MM/AAAA.")


def pedir_importe():
    while True:
        try:
            importe = float(input("Importe: "))

            if importe < 0:
                print(" El importe no puede ser negativo.")
            else:
                return importe

        except ValueError:
            print(" Introduce un número válido.")


def añadir_gasto():
    print()
    print("===== AÑADIR GASTO =====")

    fecha = pedir_fecha()
    concepto = input("Concepto: ")
    categoria = input("Categoría: ")
    importe = pedir_importe()

    cursor.execute("""
        INSERT INTO gastos (fecha, concepto, categoria, importe)
        VALUES (?, ?, ?, ?)
    """, (fecha, concepto, categoria, importe))

    conexion.commit()

    print()
    print("Gasto guardado correctamente.")


def ver_gastos():
    print()
    print("===== MIS GASTOS =====")

    cursor.execute("""
        SELECT id, fecha, concepto, categoria, importe
        FROM gastos
        ORDER BY id
    """)

    gastos = cursor.fetchall()

    if len(gastos) == 0:
        print("No tienes gastos registrados.")
        return

    for gasto in gastos:
        fecha = gasto[1] if gasto[1] else "Sin fecha"

        print(
            f"ID: {gasto[0]} | "
            f"Fecha: {fecha} | "
            f"{gasto[2]} | "
            f"{gasto[3]} | "
            f"{gasto[4]:.2f} €"
        )


def ver_resumen():
    print()
    print("===== RESUMEN =====")

    cursor.execute("SELECT SUM(importe) FROM gastos")
    resultado = cursor.fetchone()

    total = resultado[0] if resultado[0] is not None else 0

    cursor.execute("SELECT COUNT(*) FROM gastos")
    cantidad = cursor.fetchone()[0]

    print(f"Total gastado: {total:.2f} €")
    print(f"Número de gastos: {cantidad}")

    print()
    print("===== GASTOS POR CATEGORÍA =====")

    cursor.execute("""
        SELECT categoria, SUM(importe)
        FROM gastos
        GROUP BY categoria
        ORDER BY SUM(importe) DESC
    """)

    categorias = cursor.fetchall()

    if len(categorias) == 0:
        print("No hay categorías todavía.")
    else:
        for categoria, total_categoria in categorias:
            print(f"{categoria}: {total_categoria:.2f} €")


def gastos_este_mes():
    print()
    print("===== GASTOS DE ESTE MES =====")

    mes_actual = datetime.now().strftime("%m/%Y")

    cursor.execute("""
        SELECT id, fecha, concepto, categoria, importe
        FROM gastos
        WHERE substr(fecha, 4, 7) = ?
        ORDER BY id
    """, (mes_actual,))

    gastos = cursor.fetchall()

    if len(gastos) == 0:
        print("No tienes gastos registrados este mes.")
        return

    total = 0

    for gasto in gastos:
        print(
            f"ID: {gasto[0]} | "
            f"Fecha: {gasto[1]} | "
            f"{gasto[2]} | "
            f"{gasto[3]} | "
            f"{gasto[4]:.2f} €"
        )

        total += gasto[4]

    print()
    print(f"Total de este mes: {total:.2f} €")


def eliminar_gasto():
    print()
    print("===== ELIMINAR GASTO =====")

    try:
        id_gasto = int(
            input("Introduce el ID del gasto que quieres eliminar: ")
        )
    except ValueError:
        print("El ID debe ser un número.")
        return

    cursor.execute(
        "SELECT id, fecha, concepto, categoria, importe "
        "FROM gastos WHERE id = ?",
        (id_gasto,)
    )

    gasto = cursor.fetchone()

    if gasto is None:
        print("No existe ningún gasto con ese ID.")
        return

    print()
    print(
        f"Vas a eliminar: {gasto[2]} - "
        f"{gasto[3]} - {gasto[4]:.2f} €"
    )

    confirmacion = input(
        "¿Seguro que quieres eliminarlo? (s/n): "
    ).lower()

    if confirmacion == "s":
        cursor.execute(
            "DELETE FROM gastos WHERE id = ?",
            (id_gasto,)
        )

        conexion.commit()

        print("✅ Gasto eliminado correctamente.")
    else:
        print("Operación cancelada.")


# =========================
# MENÚ PRINCIPAL
# =========================

while True:
    print()
    print("===== GESTOR DE GASTOS =====")
    print("1. Añadir gasto")
    print("2. Ver gastos")
    print("3. Ver resumen")
    print("4. Gastos de este mes")
    print("5. Eliminar gasto")
    print("6. Salir")

    opcion = input("Elige una opción: ")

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
        print()
        print("Programa terminado.")
        conexion.close()
        break

    else:
        print()
        print("Opción no válida.")