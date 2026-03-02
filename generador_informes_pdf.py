import pdfkit
from jinja2 import Template

class PDFGenerator:
    def __init__(self, nombre_archivo):
        self.nombre_archivo = nombre_archivo
    
    def generar_pdf(self, ruta, datos):
        try:
            with open(ruta, 'r') as file:
                template_html = file.read()
        except FileNotFoundError:
            print("No se encontró la plantilla")
            return

        template = Template(template_html)
        html = template.render(datos)

        try:
            # Especifica la ruta completa del ejecutable wkhtmltopdf
            config = pdfkit.configuration(wkhtmltopdf=r'C:\Program Files\wkhtmltopdf\bin\wkhtmltopdf.exe')
            pdfkit.from_string(html, self.nombre_archivo, configuration=config)
            print("PDF generado")
        except Exception as e:
            print(f"Error al generar PDF: {e}")
