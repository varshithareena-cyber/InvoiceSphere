from database.models import Invoice


def search_invoices(invoice_number, vendor_name, company_code, status):
    query = Invoice.query

    if invoice_number:
        query = query.filter(
            Invoice.InvoiceNumber.like(f"%{invoice_number}%")
        )

    if vendor_name:
        query = query.filter(
            Invoice.VendorName.like(f"%{vendor_name}%")
        )

    if company_code:
        query = query.filter(
            Invoice.CompanyCode.like(f"%{company_code}%")
        )

    if status and status != "All":
        query = query.filter(
            Invoice.Status == status
        )

    return query.all()