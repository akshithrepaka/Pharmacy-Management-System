from Customer import Customer
from Medicine import Medicine
from Validity import *

class Admin:
    def __init__(self):
        self.medicines = []
        self.customers = {}

    def add_medicine(self, Medicine_NDC, Medicine_name, Medicine_quantity, Medicine_usedFor, Medicine_cost):
        for med in self.medicines:
            if med.NDC == Medicine_NDC:
                print("This medicine already exists")
                return
        new_medicine = Medicine(Medicine_NDC, Medicine_name, Medicine_quantity, Medicine_usedFor, Medicine_cost)
        self.medicines.append(new_medicine)
        print("Medicine added successfully")

    def print_all_medicines(self):
        if not self.medicines:
            return "There are no medicines"
        return ", ".join([med.name for med in self.medicines])

    def search_for_medicine(self, query):
        found_medicines = [med.name for med in self.medicines if med.name.upper().startswith(query.upper())]
        if not found_medicines:
            return "No medicine found"
        return found_medicines

    def add_customer(self, phone_number, name):
        if phone_number in self.customers:
            print("Customer already exists")
            return
        new_customer = Customer(phone_number, name)
        self.customers[new_customer.phone_number] = []
        print("Customer added successfully")

    def print_customer(self, phone_number):
        if phone_number in self.customers and self.customers[phone_number]:
            purchases = " and ".join(self.customers[phone_number])
            print(f"The customer with phone number {phone_number} purchased the medicines {purchases}")
        else:
            print("This customer has no purchases or does not exist")

    def print_all_customers(self):
        if self.customers:
            for phone, _ in self.customers.items():
                print(phone, end=' ')
        else:
            print("No customers available")

    def print_discount(self, medicine_cost):
        if medicine_cost < 1000:
            print("No discount")
        elif 1000 < medicine_cost < 5000:
            medicine_cost -= medicine_cost * 0.1
        elif 5000 <= medicine_cost < 10000:
            medicine_cost -= medicine_cost * 0.2
        else:
            medicine_cost -= medicine_cost * 0.3
        print("The Amount after discount is ", medicine_cost)

    def print_bill(self, phone_number):
        if phone_number not in self.customers:
            print("Customer not found")
            return
        bill = sum(self.customers[phone_number])
        print("Total bill: ", bill)
