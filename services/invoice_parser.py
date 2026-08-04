import re


def parse_invoice(text):

    data = {
        "invoice_number": "",
        "date": "",
        "seller": "",
        "customer": "",
        "phone": "",
        "email": "",
        "subtotal": "",
        "gst": "",
        "grand_total": ""
    }

    lines = [line.strip() for line in text.split("\n") if line.strip()]

    for i, line in enumerate(lines):

        lower = line.lower()

        # -------------------------
        # Invoice Number
        # -------------------------

        if any(word in lower for word in [
            "invoice no",
            "invoice number",
            "invoice #",
            "inv no",
            "bill no"
        ]):

            if i + 1 < len(lines):
                data["invoice_number"] = lines[i + 1]

        # -------------------------
        # Date
        # -------------------------

        if any(word in lower for word in [
            "date",
            "invoice date"
        ]):

            if i + 1 < len(lines):
                data["date"] = lines[i + 1]

        # -------------------------
        # Seller
        # -------------------------

        if any(word in lower for word in [
            "seller",
            "vendor",
            "supplier",
            "from",
            "company"
        ]):

            if i + 1 < len(lines):
                data["seller"] = lines[i + 1]

        # -------------------------
        # Customer
        # -------------------------

        if any(word in lower for word in [
            "bill to",
            "customer",
            "buyer",
            "ship to"
        ]):

            if i + 1 < len(lines):
                data["customer"] = lines[i + 1]

        # -------------------------
        # Phone
        # -------------------------

        if re.search(r"\d{3}[- ]?\d{3}[- ]?\d{4}", line):

            if not data["phone"]:
                data["phone"] = line

        # -------------------------
        # Email
        # -------------------------

        if "@" in line:

            data["email"] = line

        # -------------------------
        # GST
        # -------------------------

        if "gst" in lower:

            amount = re.findall(r"\d+\.\d+|\d+", line)

            if amount:

                data["gst"] = amount[-1]

        # -------------------------
        # Grand Total
        # -------------------------

        if any(word in lower for word in [
            "grand total",
            "amount due",
            "total amount",
            "net amount",
            "total"
        ]):

            amount = re.findall(r"\d+\.\d+|\d+", line)

            if amount:

                data["grand_total"] = amount[-1]

    return data