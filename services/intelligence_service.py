from database.models import InvoiceHeader


def get_all_invoices():

    return InvoiceHeader.query.order_by(
        InvoiceHeader.InvoiceID.desc()
    ).all()


def find_similar_invoices(invoice_id):

    current_invoice = InvoiceHeader.query.filter_by(
        InvoiceID=invoice_id
    ).first()

    if not current_invoice:
        return None, []

    other_invoices = InvoiceHeader.query.filter(
        InvoiceHeader.InvoiceID != invoice_id
    ).all()

    similar_invoices = []

    for invoice in other_invoices:

        score = 0
        reasons = []

        # --------------------------------
        # Same Vendor
        # --------------------------------

        if (
            invoice.VendorID and
            current_invoice.VendorID and
            invoice.VendorID == current_invoice.VendorID
        ):

            score += 35
            reasons.append("Same vendor")

        # --------------------------------
        # Same Customer
        # --------------------------------

        if (
            invoice.CustomerID and
            current_invoice.CustomerID and
            invoice.CustomerID == current_invoice.CustomerID
        ):

            score += 25
            reasons.append("Same customer")

        # --------------------------------
        # Invoice Amount Comparison
        # --------------------------------

        if (
            current_invoice.GrandTotal is not None and
            invoice.GrandTotal is not None
        ):

            current_amount = float(
                current_invoice.GrandTotal
            )

            invoice_amount = float(
                invoice.GrandTotal
            )

            difference = abs(
                current_amount - invoice_amount
            )

            # Exactly same amount

            if difference == 0:

                score += 30
                reasons.append("Same invoice amount")

            # Within 5%

            elif (
                current_amount > 0 and
                difference <= current_amount * 0.05
            ):

                score += 20
                reasons.append(
                    "Invoice amount is within 5%"
                )

            # Within 10%

            elif (
                current_amount > 0 and
                difference <= current_amount * 0.10
            ):

                score += 10
                reasons.append(
                    "Invoice amount is within 10%"
                )

        # --------------------------------
        # Invoice Date Comparison
        # --------------------------------

        if (
            current_invoice.InvoiceDate and
            invoice.InvoiceDate
        ):

            days_difference = abs(
                (
                    current_invoice.InvoiceDate -
                    invoice.InvoiceDate
                ).days
            )

            # Same date

            if days_difference == 0:

                score += 10
                reasons.append("Same invoice date")

            # Within 3 days

            elif days_difference <= 3:

                score += 7
                reasons.append(
                    "Invoice dates are within 3 days"
                )

            # Within 7 days

            elif days_difference <= 7:

                score += 4
                reasons.append(
                    "Invoice dates are within 7 days"
                )

        # --------------------------------
        # Only show meaningful matches
        # --------------------------------

        if score >= 20:

            similar_invoices.append({

                "invoice": invoice,

                "score": score,

                "reasons": reasons

            })

    # Highest similarity first

    similar_invoices.sort(
        key=lambda x: x["score"],
        reverse=True
    )

    return current_invoice, similar_invoices
