from flask import render_template
import requests

def send_email(subject, recipient, template, **kwargs):
    from app import mail
    from flask_mail import Message
    try:
        msg = Message(
            subject,
            recipients=[recipient],
            sender='ramyasowmiya96@gmail.com'
        )
        msg.html = render_template(template, **kwargs)
        mail.send(msg)
        print("Email sent successfully")
    except Exception as e:
        print("Error sending email:", e)

def send_sms(phone_number, message):
    # Your existing SMS function here
    print(f"Sending SMS to {phone_number}: {message}")
    return True
