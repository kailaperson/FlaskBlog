import smtplib
import ssl

from settings import Settings


def create_smtp_connection():
    context = ssl.create_default_context()
    server = smtplib.SMTP(Settings.SMTP_SERVER, Settings.SMTP_PORT)
    server.ehlo()
    server.starttls(context=context)
    server.ehlo()
    server.login(Settings.SMTP_MAIL, Settings.SMTP_PASSWORD)
    return server 