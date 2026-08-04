from database.db import db
from database.models import Customer


# Get all customers
def get_all_customers():
    return Customer.query.order_by(Customer.CustomerID.desc()).all()


# Add customer
def add_customer(data):

    customer = Customer(
        CustomerName=data["CustomerName"],
        CompanyName=data["CompanyName"],
        Email=data["Email"],
        Phone=data["Phone"],
        GSTNumber=data["GSTNumber"],
        Address=data["Address"],
        City=data["City"],
        State=data["State"],
        Pincode=data["Pincode"]
    )

    db.session.add(customer)
    db.session.commit()


# Get customer by ID
def get_customer(customer_id):
    return Customer.query.get(customer_id)


# Update customer
def update_customer(customer_id, data):

    customer = Customer.query.get(customer_id)

    if customer:

        customer.CustomerName = data["CustomerName"]
        customer.CompanyName = data["CompanyName"]
        customer.Email = data["Email"]
        customer.Phone = data["Phone"]
        customer.GSTNumber = data["GSTNumber"]
        customer.Address = data["Address"]
        customer.City = data["City"]
        customer.State = data["State"]
        customer.Pincode = data["Pincode"]

        db.session.commit()


# Delete customer
def delete_customer(customer_id):

    customer = Customer.query.get(customer_id)

    if customer:
        db.session.delete(customer)
        db.session.commit()


# Search customer
def search_customers(keyword):

    return Customer.query.filter(
        Customer.CustomerName.like(f"%{keyword}%")
    ).all()