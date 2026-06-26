import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart


usuario = "dessantos@romi.com"
senha = "DI390698di"

destinatarios = [
    "dessantos@romi.com",
    "diegoedusantos1205@gmail.com"
]

msg = MIMEMultipart()

msg["From"] = usuario
msg["To"] = ", ".join(destinatarios)
msg["Subject"] = "Teste envio de email múltiplo"

html = """
<h1>Olá pessoal</h1>
<p>Esse email foi enviado para várias pessoas.</p>
"""

msg.attach(MIMEText(html, "html"))

smtp = smtplib.SMTP("smtp.office365.com", 587)

smtp.starttls()

smtp.login(usuario, senha)

smtp.sendmail(
    usuario,
    destinatarios,  # aqui vai a lista
    msg.as_string()
)

smtp.quit()

print("Email enviado")