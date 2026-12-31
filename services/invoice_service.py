from database.models import InvoiceHeader


def search_invoices(invoice_number):

    return InvoiceHeader.query.filter(
        InvoiceHeader.InvoiceNumber.like(
            f"%{invoice_number}%"
        )
    ).all()


def search_invoices_by_status(status):

    return InvoiceHeader.query.filter(
        InvoiceHeader.Status == status
    ).order_by(
        InvoiceHeader.InvoiceID.desc()
    ).all()


def get_all_invoices():

    return InvoiceHeader.query.order_by(
        InvoiceHeader.InvoiceID.desc()
    ).all()
