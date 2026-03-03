import tkinter as tk
from tkinter import ttk
from correo import Correo
from grafico import Graficos
from pdf import PDFGenerator
from database import Database

class App:
    def __init__(self, root):
        self.root = root
        self.root.title("Gestión de Datos")
        self.frame = ttk.Frame(root, padding="10")
        self.frame.grid(row=0, column=0)

        ttk.Button(self.frame, text="Enviar Correo", command=self.enviar_correo).grid(row=0, column=0)
        ttk.Button(self.frame, text="Generar Gráfico", command=self.generar_grafico).grid(row=1, column=0)
        ttk.Button(self.frame, text="Generar PDF", command=self.generar_pdf).grid(row=2, column=0)

    def enviar_correo(self):
        correo = Correo("rosa.cosas.insti@gmail.com", "riln rlox qejr usga")
        correo.enviar("mascuenta69@gmail.com", "Asunto de validation", "Contenido del correo de validation.")

    def generar_grafico(self):
        db = Database("mi_base_de_datos.db")  # Aquí debes poner la ruta de tu base de datos
        graficos = Graficos(db)
        graficos.generar("SELECT nombre, edad FROM usuarios", "Edades de Usuarios")

    def generar_pdf(self):
        pdf = PDFGenerator("informe_usuarios.pdf")
        pdf.generar_pdf("template.html", {"usuarios": [{"nombre": "Juan", "edad": 28}, {"nombre": "Ana", "edad": 35}]})

# Ejecución de la aplicación
root = tk.Tk()
app = App(root)
root.mainloop()

