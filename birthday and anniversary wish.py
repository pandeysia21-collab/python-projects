import smtplib
from email.mime.text import MIMEText
sender = "pandeysia21@gmail.com"
password = "qklb bgdj mjav kmch"
receiver = input("ENTER RECEIVER EMAIL:")
name = input("ENTER YOUR NAME:")
msg = MIMEText(f"🎂 HAPPY BIRTHDAY , {name} 💐 and HAVE A GREAT DAY 😊😇")
msg['subject'] = "🎂HAPPY BIRTHDAY!😊"
msg['From'] = sender
msg['To'] = receiver
server = smtplib.SMTP_SSL("smtp.gmail.com", 465)
server.login(sender , password)
server.send_message(msg)
server.quit()
print("Email send sucessfully")