import sqlite3
import os

class Database:
    def __init__(self, db_file):
        # Si no existe el archivo .db, SQLite lo creará automáticamente
        self.db_file = db_file
        self.conn = sqlite3.connect(self.db_file)
        self.cursor = self.conn.cursor()
        self.crear_tabla()
        self.insertar_datos()

    def crear_tabla(self):
        """ Crea la tabla si no existe """
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS usuarios (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nombre TEXT NOT NULL,
                edad INTEGER NOT NULL
            )
        ''')
        self.conn.commit()

    def insertar_datos(self):
        """ Inserta datos predeterminados en la tabla si está vacía """
        self.cursor.execute("SELECT COUNT(*) FROM usuarios")
        if self.cursor.fetchone()[0] == 0:  # Si la tabla está vacía
            usuarios_predeterminados = [
                ('Juan', 30),
                ('Ana', 25),
                ('Luis', 35),
                ('Pedro', 40),
                ('Laura', 22)
            ]
            self.cursor.executemany('''
                INSERT INTO usuarios (nombre, edad) VALUES (?, ?)
            ''', usuarios_predeterminados)
            self.conn.commit()
            print("Datos predeterminados insertados.")
        else:
            print("La base de datos ya tiene datos.")

    def ejecutar(self, consulta, valores=None):
        """ Ejecuta una consulta SQL """
        self.cursor.execute(consulta, valores) if valores else self.cursor.execute(consulta)

    def obtener_datos(self, consulta):
        """ Obtiene los datos de una consulta """
        self.cursor.execute(consulta)
        return self.cursor.fetchall()

    def cerrar(self):
        """ Cierra la conexión a la base de datos """
        self.cursor.close()
        self.conn.close()
