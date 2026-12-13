class Customer:
    def __init__(self, name,  mobile):
        self.name = name 
        self.mobile = mobile
        self.loyalty_points = 0

    def display_customer(self):
        print("\nCustomer Details")
        print("--------------------")
        print("Name:",self.name)
        print("Mobile:",self.mobile)

    def add_loyalty_points(self,amount):
        points= int(amount / 100)
        self.loyalty_points += points
        return points

