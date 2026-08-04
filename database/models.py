from database.db import db


# ==========================
# User Model
# ==========================

class User(db.Model):
    __tablename__ = "users"

    UserID = db.Column(db.Integer, primary_key=True)
    Username = db.Column(db.String(50), unique=True, nullable=False)
    Password = db.Column(db.String(255), nullable=False)
    FullName = db.Column(db.String(100))
    Role = db.Column(db.String(30))

    def __repr__(self):
        return f"<User {self.Username}>"


# ==========================
# Invoice Model
# ==========================

class Invoice(db.Model):
    __tablename__ = "invoicedetails"

    InvoiceID = db.Column(db.Integer, primary_key=True)
    InvoiceNumber = db.Column(db.String(50), nullable=False)
    VendorNumber = db.Column(db.String(50))
    VendorName = db.Column(db.String(200))
    InvoiceDate = db.Column(db.Date)
    InvoiceAmount = db.Column(db.Numeric(10, 2))
    CompanyCode = db.Column(db.String(20))
    Status = db.Column(db.String(30))
    FilePath = db.Column(db.String(500))

    def __repr__(self):
        return f"<Invoice {self.InvoiceNumber}>"


# ==========================
# Customer Model
# ==========================

class Customer(db.Model):
    __tablename__ = "customers"

    CustomerID = db.Column(db.Integer, primary_key=True)
    CustomerName = db.Column(db.String(150), nullable=False)
    CompanyName = db.Column(db.String(150))
    Email = db.Column(db.String(150))
    Phone = db.Column(db.String(20))
    GSTNumber = db.Column(db.String(30))
    Address = db.Column(db.Text)
    City = db.Column(db.String(100))
    State = db.Column(db.String(100))
    Pincode = db.Column(db.String(10))

    CreatedAt = db.Column(
        db.DateTime,
        server_default=db.func.current_timestamp()
    )

    def __repr__(self):
        return f"<Customer {self.CustomerName}>"


# ==========================
# Vendor Model
# ==========================

class Vendor(db.Model):
    __tablename__ = "vendors"

    VendorID = db.Column(db.Integer, primary_key=True)
    VendorName = db.Column(db.String(150), nullable=False)
    CompanyName = db.Column(db.String(150))
    Email = db.Column(db.String(150))
    Phone = db.Column(db.String(20))
    GSTNumber = db.Column(db.String(30))
    Address = db.Column(db.Text)
    City = db.Column(db.String(100))
    State = db.Column(db.String(100))
    Pincode = db.Column(db.String(10))

    CreatedAt = db.Column(
        db.DateTime,
        server_default=db.func.current_timestamp()
    )

    def __repr__(self):
        return f"<Vendor {self.VendorName}>"


# ==========================
# Invoice Header Model
# ==========================

class InvoiceHeader(db.Model):
    __tablename__ = "invoice_header"

    InvoiceID = db.Column(db.Integer, primary_key=True)

    InvoiceNumber = db.Column(
        db.String(30),
        unique=True
    )

    CustomerID = db.Column(
        db.Integer,
        db.ForeignKey("customers.CustomerID")
    )

    VendorID = db.Column(
        db.Integer,
        db.ForeignKey("vendors.VendorID")
    )

    InvoiceDate = db.Column(db.Date)

    SubTotal = db.Column(db.Numeric(12, 2))

    GSTAmount = db.Column(db.Numeric(12, 2))

    GrandTotal = db.Column(db.Numeric(12, 2))

    Status = db.Column(
        db.String(30),
        default="Pending"
    )

    # ==========================
    # Payment Tracking
    # ==========================

    PaymentStatus = db.Column(
        db.String(20),
        default="Pending"
    )

    DueDate = db.Column(db.Date)

    PaymentDate = db.Column(db.Date)

    CreatedAt = db.Column(
        db.DateTime,
        server_default=db.func.current_timestamp()
    )

    def __repr__(self):
        return f"<InvoiceHeader {self.InvoiceNumber}>"


# ==========================
# Invoice Item Model
# ==========================

class InvoiceItem(db.Model):
    __tablename__ = "invoice_items"

    ItemID = db.Column(db.Integer, primary_key=True)

    InvoiceID = db.Column(
        db.Integer,
        db.ForeignKey("invoice_header.InvoiceID")
    )

    ItemName = db.Column(db.String(150))

    Quantity = db.Column(db.Integer)

    UnitPrice = db.Column(db.Numeric(10, 2))

    GSTPercent = db.Column(db.Numeric(5, 2))

    Total = db.Column(db.Numeric(12, 2))

    def __repr__(self):
        return f"<InvoiceItem {self.ItemName}>"