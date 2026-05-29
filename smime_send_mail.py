import smtplib, ssl, subprocess
from email.message import EmailMessage
from getpass import getpass

# ---------- USER INPUT ----------
sender_email = input("Enter SENDER email: ")
sender_app_password = getpass("Enter Gmail APP PASSWORD: ")
receiver_email = input("Enter RECEIVER email: ")
message = input("Enter message to send:\n")

# ---------- SAVE MESSAGE ----------
with open("message.txt", "w") as f:
    f.write(message)

# ---------- S/MIME SIGN ----------
subprocess.run([
    "openssl", "smime", "-sign",
    "-in", "message.txt",
    "-signer", "sender_cert.pem",
    "-inkey", "sender_private.pem",
    "-out", "signed_message.pem",
    "-outform", "PEM","-nodetach"
])

# ---------- S/MIME ENCRYPT ----------
subprocess.run([
    "openssl", "smime", "-encrypt",
    "-in", "signed_message.pem",
    "-out", "encrypted_message.pem",
    "-outform", "PEM",
    "receiver_cert.pem"
])

# ---------- READ ENCRYPTED CONTENT ----------
with open("encrypted_message.pem", "r") as f:
    encrypted_content = f.read()

# ---------- EMAIL ----------
email = EmailMessage()
email["From"] = sender_email
email["To"] = receiver_email
email["Subject"] = "S/MIME Secure Email"
email.set_content(encrypted_content)

context = ssl.create_default_context()
with smtplib.SMTP("smtp.gmail.com", 587) as server:
    server.starttls(context=context)
    server.login(sender_email, sender_app_password)
    server.send_message(email)

print("\n✅ S/MIME encrypted & signed email sent successfully")
