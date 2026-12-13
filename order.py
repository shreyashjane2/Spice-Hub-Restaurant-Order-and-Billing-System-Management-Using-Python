# order 
from menu import menu
class Order:
    def __init__(self):
        self.cart = {}

    def add_item(self,item_id, quantity):

        if item_id not in  menu:
            print("Invalid Item ID.")
            return
        if quantity <=0:
            print("Quantity must be greater than 0.")
            return
        item = menu[item_id]
        if item_id in self.cart:
            self.cart[item_id]["quantity"] += quantity
        else:
            self.cart[item_id] = {
                "name": item["name"],
                "price": item["price"],
                "quantity": quantity
            }
        print(item["name"],"added successfully.")

    def remove_item(self,item_id):
        if item_id in self.cart:
            removed_item = self.cart[item_id]["name"]
            del self.cart[item_id]
            print(remove_item, "removed from order.")
        else:
            print("Item not found in cart.")

    def view_cart(self):
        if not self.cart:
            print("\nCart is empty.")
            return
        print("\n" + "=" * 50 )
        print("            YOUR ORDER"  )
        print("=" * 50)
        print(f"{'Item':<25}{'Qty':<10}{'Amount'}")
        print("-" * 50)
        for item in self.cart.values():
            amount = item ["price"] * item["quantity"]
            print(
                f"{item['name']:<25}"
                f"{item['quantity']:<10}"
                f"Rs.{amount}"
            )
        print("=" * 50)

    def calculate_subtotal(self):
        subtotal = 0 
        for item in self.cart.values():
            subtotal += item["price"] * item["quantity"]
        return subtotal



    