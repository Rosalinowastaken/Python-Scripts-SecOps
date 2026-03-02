import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText

class Correo:
    def __init__(self, correo, password):
        self.correo = correo
        self.password = password

    def enviar(self, destinatario, asunto, contenido):
        try:
            servidor = smtplib.SMTP("smtp.gmail.com", 587)
            servidor.starttls()
            servidor.login(self.correo, self.password)

            mensaje = MIMEMultipart()
            mensaje['From'] = self.correo
            mensaje['To'] = destinatario
            mensaje['Subject'] = asunto
            mensaje.attach(MIMEText(contenido, 'plain', 'utf-8'))  # Asegurarse de usar UTF-8 aquí

            servidor.sendmail(self.correo, destinatario, mensaje.as_string())
            servidor.quit()
            print("Correo enviado")
        except Exception as e:
            print(f"Error al enviar correo: {e}")
