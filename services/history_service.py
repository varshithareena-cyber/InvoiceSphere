from database.db import db
from sqlalchemy import text


def get_download_history(invoice_number="", username=""):

    sql = """
    SELECT
        DownloadID,
        Username,
        InvoiceNumber,
        DownloadTime
    FROM downloadhistory
    WHERE 1=1
    """

    params = {}

    if invoice_number:
        sql += " AND InvoiceNumber LIKE :invoice_number"
        params["invoice_number"] = f"%{invoice_number}%"

    if username:
        sql += " AND Username LIKE :username"
        params["username"] = f"%{username}%"

    sql += " ORDER BY DownloadTime DESC"

    result = db.session.execute(text(sql), params)

    return result.mappings().all()