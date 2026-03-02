import matplotlib.pyplot as plt

class Graficos:
    def __init__(self, db):
        self.db = db

    def generar(self, consulta_sql, titulo):
        datos = self.db.obtener_datos(consulta_sql)
        if not datos:
            print("No hay datos para hacer gráfico")
            return

        nombres, valores = zip(*datos)
        
        plt.bar(nombres, valores, color="skyblue")
        plt.title(titulo)
        plt.xticks(rotation=45)
        plt.grid(axis="y", linestyle="--", alpha=0.7)
        plt.show()
