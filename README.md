# 📧 Python Email Sender

Automação simples para envio de e-mails utilizando **Python + SMTP**.

Este projeto permite enviar e-mails automaticamente sem precisar abrir o Outlook, podendo enviar para múltiplos destinatários e utilizando autenticação com conta de e-mail.

---

## 🚀 Funcionalidades

✅ Envio automático de e-mails  
✅ Suporte a HTML no corpo da mensagem  
✅ Envio para múltiplos destinatários  
✅ Não depende do Outlook instalado  
✅ Compatível com Microsoft 365 / Outlook SMTP  
✅ Pode ser utilizado em automações e integrações

---

## 🛠️ Tecnologias utilizadas

- Python 3
- SMTP
- Biblioteca padrão:
  - `smtplib`
  - `email`

---

# 📂 Estrutura do projeto

```
📦 python-email-sender
 ┣ 📜 enviar_email.py
 ┗ 📜 README.md
```

---

# ⚙️ Configuração

## 1. Clone o repositório

```bash
git clone https://github.com/seuusuario/python-email-sender.git
```

Entre na pasta:

```bash
cd python-email-sender
```

---

## 2. Configure suas credenciais

No arquivo `enviar_email.py` informe:

```python
usuario = "seuemail@empresa.com"
senha = "suasenha"
```

⚠️ **Recomendação:**  
Em ambientes reais, utilize variáveis de ambiente para não deixar senha exposta no código.

Exemplo:

```python
import os

usuario = os.getenv("EMAIL_USUARIO")
senha = os.getenv("EMAIL_SENHA")
```

---

# 📩 Exemplo de envio

```python
destinatarios = [
    "usuario1@email.com",
    "usuario2@email.com"
]

msg["To"] = ", ".join(destinatarios)
```

O e-mail será enviado para todos os destinatários informados.

---

# ▶️ Executando o projeto

Execute:

```bash
python enviar_email.py
```

Resultado esperado:

```
Email enviado
```

---

# 🌐 Configuração SMTP Microsoft 365

O projeto utiliza:

```
Servidor:
smtp.office365.com

Porta:
587

Segurança:
TLS
```

---

# 🔐 Segurança

Não envie seu código com senha publicada.

Adicione arquivos sensíveis no `.gitignore`:

```
.env
config.py
```

---

# 💡 Possíveis aplicações

Este projeto pode ser utilizado para:

- 📊 Envio automático de relatórios
- 🤖 Integração com sistemas de IA
- 📄 Notificações de processos
- 🏢 Automações corporativas
- 📈 Envio de resultados de análises

---

# 📌 Melhorias futuras

- [ ] Suporte a anexos
- [ ] Templates de e-mail
- [ ] Logs de envio
- [ ] Integração com Microsoft Graph API
- [ ] Interface gráfica

---

## 👨‍💻 Autor

Diego Eduardo da Silva Santos

---

⭐ Se este projeto ajudou você, deixe uma estrela no repositório!
