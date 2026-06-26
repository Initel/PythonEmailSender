import win32com.client as win32

outlook = win32.Dispatch('outlook.application')

email = outlook.CreateItem(0)

email.To = "lfvieira@romi.com"
email.Subject = "Teste envio de email"
email.HTMLBody = """ 

<h1>Olá Leticia, ignore esse email, é apenas um teste. </h1>
<br>
<p>Obrigado pela atenção (:</p>
<br>
<p>Atte.</p>
<p>Diego Eduardo da Silva Santos</p>
"""

email.Send()
print("Email Enviado")