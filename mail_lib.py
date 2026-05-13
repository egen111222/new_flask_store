from flask_mail import Mail
from flask_mail import Message


mail = Mail()


def send_message(recipients=[],
                 body=""):
    message = Message(subject="Hello",
                      sender="ЛЕКТОР",
                      recipients=recipients,
                      body=body)
    mail.send(message)
