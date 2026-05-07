import smtplib
from email.message import EmailMessage


class MailConfigurationError(RuntimeError):
    pass


def send_contact_email(app, submission):
    smtp_username = app.config.get('SMTP_USERNAME', '').strip()
    smtp_password = app.config.get('SMTP_PASSWORD', '').strip()
    smtp_server = app.config.get('SMTP_SERVER', 'smtp.gmail.com').strip()
    smtp_port = int(app.config.get('SMTP_PORT', 465))
    recipient = app.config.get('CONTACT_TO_EMAIL', '').strip() or smtp_username
    sender_name = app.config.get('CONTACT_SENDER_NAME', app.config.get('PROJECT_NAME', 'Portfolio'))

    if not smtp_username or not smtp_password or not recipient:
        raise MailConfigurationError(
            'SMTP credentials are missing. Set SMTP_USERNAME, SMTP_PASSWORD, and CONTACT_TO_EMAIL.'
        )

    stored_lines = submission.message.splitlines()
    submitted_subject = ''
    if stored_lines and stored_lines[0].startswith('Subject: '):
        submitted_subject = stored_lines[0].removeprefix('Subject: ').strip()

    message = EmailMessage()
    message['Subject'] = (
        f'Portfolio contact: {submitted_subject}'
        if submitted_subject
        else f'Portfolio contact from {submission.name}'
    )
    message['From'] = f'{sender_name} <{smtp_username}>'
    message['To'] = recipient
    message['Reply-To'] = submission.email
    message.set_content(
        '\n'.join(
            [
                f'Name: {submission.name}',
                f'Email: {submission.email}',
                f'Submitted at: {submission.created_at.isoformat()}',
                '',
                'Message:',
                submission.message,
            ]
        )
    )

    with smtplib.SMTP_SSL(smtp_server, smtp_port, timeout=20) as server:
        server.login(smtp_username, smtp_password)
        server.send_message(message)
