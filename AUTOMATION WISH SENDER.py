import smtplib
from email.mime.text import MIMEText
from datetime import datetime
import time

sender = "pandeysia21@gmail.com"
password = "qklb bgdj mjav kmch"

receiver = input("ENTER RECEIVER EMAIL:")
name = input("ENTER RECEIVER NAME:")
dob = input("ENTER YOUR BIRTHDAY(dd-mm):") # 03-11

send_hour  = 13
send_minutes = 53

print("WAITING FOR THE CORRECT TIME TO SEND WISHES...")
while True:
    now = datetime.now()
    today = now.strftime("%d-%m")

    if dob == today and now.hour == send_hour and now.minute == send_minutes:

         msg = MIMEText(f"🎂 HAPPY BIRTHDAY , {name} 💐 and HAVE A GREAT DAY 😊😇")
         msg['subject'] = "🎂HAPPY BIRTHDAY!😊"
         msg['From'] = sender
         msg['To'] = receiver

         try:
            server = smtplib.SMTP_SSL("smtp.gmail.com", 465)
            server.login(sender , password)
            server.send_message(msg)
            server.quit()
            print("Email send sucessfully")
         except Exception as e:
             print("FAILED TO SEND WISHES", e)
         break

    time.sleep(30) #wait 30 second before checking again

