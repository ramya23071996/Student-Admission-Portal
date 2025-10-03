import os

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY', 'your-secret-key')
    SQLALCHEMY_DATABASE_URI = 'sqlite:///students.db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # Email SMTP config (using Gmail SMTP for example)
    MAIL_SERVER = 'smtp.gmail.com'
    MAIL_PORT = 587
    MAIL_USE_TLS = True
    MAIL_USERNAME = 'ramyasowmiya96@gmail.com'
    MAIL_PASSWORD = 'poqy biep tsrt pfgo'  # Your app password here
    MAIL_DEFAULT_SENDER = 'ramyasowmiya96@gmail.com'

    # SMS Gateway Config (Example placeholder, use real API config)
    SMS_API_KEY = os.environ.get('SMS_API_KEY')
    SMS_API_SECRET = os.environ.get('SMS_API_SECRET')
    SMS_SENDER_ID = 'ADMPORTAL'
