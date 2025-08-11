from Admin import Admin
from Validity import input_is_valid

class OperationsManager:
    def __init__(self):
        self.admin = Admin()

    def print_menu(self):
        print("\nProgram Options:")
        options = [
            '1) Add medicine',
            '2) Print all medicines',
            '3) Print medicine by prefix',
            '4) Add customer',
            '5) Print customer purchases',
            '6) Print all customers',
            '7) Print discount',
            '8) Print bill',
            '9) Exit'
        ]
        print('\n'.join(options))
        return self.get_choice(len(options))

    def get_choice(self, num_options):
        msg = f"Enter your choice from 1 to {num_options}: "
        return input_is_valid(msg, 1, num_options)

    def add_medicine(self):
        Medicine_NDC = input("Please Enter the Medicine NDC: ")
        Medicine_name = input("Please Enter the Medicine Name: ")
        Medicine_quantity = int(input("Please Enter the Medicine Quantity: "))
        Medicine_usedFor = input("Please Enter what the Medicine is used for: ")
        Medicine_cost = float(input("Please Enter the Medicine Cost: "))
        self.admin.add_medicine(Medicine_NDC, Medicine_name, Medicine_quantity, Medicine_usedFor, Medicine_cost)

    def run(self):
        while True:
            choice = self.print_menu()

            if choice == 1:
                self.add_medicine()
            elif choice == 2:
                print(self.admin.print_all_medicines())
            elif choice == 3:
                prefix = input("Enter medicine name prefix: ")
                print(self.admin.search_for_medicine(prefix))
            elif choice == 4:
                phone = input("Enter customer phone number: ")
                name = input("Enter customer name: ")
                self.admin.add_customer(phone, name)
            elif choice == 5:
                phone = input("Enter customer phone number to view purchases: ")
                self.admin.print_customer(phone)
            elif choice == 6:
                self.admin.print_all_customers()
            elif choice == 7:
                cost = float(input("Enter medicine cost for discount calculation: "))
                self.admin.print_discount(cost)
            elif choice == 8:
                phone = input("Enter customer phone number for bill: ")
                self.admin.print_bill(phone)
            elif choice == 9:
                print("Exiting program. Goodbye!")
                break

if __name__ == "__main__":
    OperationsManager().run()
