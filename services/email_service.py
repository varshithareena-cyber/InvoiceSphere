from flask_mail import Message

from extensions import mail


def send_invoice_email(customer_email, invoice_number, pdf_path):

    msg = Message(

        subject=f"Invoice {invoice_number}",

        recipients=[customer_email]

    )

    msg.body = f"""
Dear Customer,

Greetings from InvoiceSphere.

Please find your invoice attached.

Invoice Number: {invoice_number}

Thank you for doing business with us.

Regards,
InvoiceSphere Team
"""

    with open(pdf_path, "rb") as pdf:

        msg.attach(

            filename=f"{invoice_number}.pdf",

            content_type="application/pdf",

            data=pdf.read()

        )

    mail.send(msg)