from database.db import db
from database.models import Vendor


# ==========================
# Get All Vendors
# ==========================

def get_all_vendors():
    return Vendor.query.order_by(Vendor.VendorID.desc()).all()


# ==========================
# Add Vendor
# ==========================

def add_vendor(data):

    vendor = Vendor(

        VendorName=data["VendorName"],
        CompanyName=data["CompanyName"],
        Email=data["Email"],
        Phone=data["Phone"],
        GSTNumber=data["GSTNumber"],
        Address=data["Address"],
        City=data["City"],
        State=data["State"],
        Pincode=data["Pincode"]

    )

    db.session.add(vendor)
    db.session.commit()


# ==========================
# Get Vendor By ID
# ==========================

def get_vendor(vendor_id):
    return Vendor.query.get(vendor_id)


# ==========================
# Update Vendor
# ==========================

def update_vendor(vendor_id, data):

    vendor = Vendor.query.get(vendor_id)

    if vendor:

        vendor.VendorName = data["VendorName"]
        vendor.CompanyName = data["CompanyName"]
        vendor.Email = data["Email"]
        vendor.Phone = data["Phone"]
        vendor.GSTNumber = data["GSTNumber"]
        vendor.Address = data["Address"]
        vendor.City = data["City"]
        vendor.State = data["State"]
        vendor.Pincode = data["Pincode"]

        db.session.commit()


# ==========================
# Delete Vendor
# ==========================

def delete_vendor(vendor_id):

    vendor = Vendor.query.get(vendor_id)

    if vendor:

        db.session.delete(vendor)
        db.session.commit()


# ==========================
# Search Vendors
# ==========================

def search_vendors(keyword):

    return Vendor.query.filter(

        Vendor.VendorName.like(f"%{keyword}%")

    ).all()
