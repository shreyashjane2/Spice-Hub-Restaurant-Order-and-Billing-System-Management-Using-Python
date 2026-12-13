# main.py
from menu import display_menu
from customer import Customer
from order import Order
from billing import calculate_bill
from reports import save_order

print("=" * 60)
print("              WELCOME TO SPICEHUB RESTAURANT")
print("=" * 60)

# Customer Details
name = input("Enter Customer Name: ")
mobile = input("Enter Mobile Number: ")
customer = Customer(name, mobile)
customer.display_customer()

# Order Type
print("\nOrder Type")
print("1. Dine-In")
print("2. Takeaway")
order_type_choice = input("Choose Order Type: ")
if order_type_choice == "1":
    order_type = "Dine-In"
    table_no = input("Enter Table Number: ")
else:
    order_type = "Takeaway"
    table_no = "-"

# Create Order Object
order = Order()

# Main Menu
while True:
    print("\n" + "=" * 40)
    print("1. View Menu")
    print("2. Add Item")
    print("3. Remove Item")
    print("4. View Cart")
    print("5. Generate Bill")
    print("6. Exit")
    print("=" * 40)
    choice = input("Enter your choice: ")

    # View Menu
    if choice == "1":
        display_menu()

    # Add Item
    elif choice == "2":
        display_menu()
        try:
            item_id = int(input("Enter Item ID: "))
            quantity = int(input("Enter Quantity: "))
            order.add_item(item_id, quantity)
        except ValueError:
            print("Please enter numbers only.")

    # Remove Item
    elif choice == "3":
        try:
            item_id = int(input("Enter Item ID to remove: "))
            order.remove_item(item_id)
        except ValueError:
            print("Please enter valid Item ID.")

    # View Cart
    elif choice == "4":
        order.view_cart()

    # Generate Bill
    elif choice == "5":
        if not order.cart:
            print("Cannot generate bill. Cart is empty.")
            continue
        subtotal = order.calculate_subtotal()
        print("\nAvailable Coupons")
        print("SAVE100 - Rs.100 off above Rs.1000")
        print("SAVE200 - Rs.200 off above Rs.2000")
        print("FOOD10  - 10% off above Rs.1500")
        coupon = input("Enter Coupon Code or press Enter to skip: ")
        gst, discount, final_amount = calculate_bill(subtotal,coupon)


        # Loyalty Points
        points = customer.add_loyalty_points(final_amount)
        # Final Bill
        print("\n" + "=" * 60)
        print("                     SPICEHUB RESTAURANT")
        print("=" * 60)
        print("Customer :", customer.name)
        print("Mobile   :", customer.mobile)
        print("Order    :", order_type)
        if order_type == "Dine-In":
            print("Table No :", table_no)
        print("-" * 60)
        print(
            f"{'Item':<25}"
            f"{'Qty':<10}"
            f"{'Price':<10}"
            f"{'Amount'}"
        )
        print("-" * 60)
        for item in order.cart.values():
            amount = item["price"] * item["quantity"]
            print(
                f"{item['name']:<25}"
                f"{item['quantity']:<10}"
                f"Rs.{item['price']:<9}"
                f"Rs.{amount}"
            )
        print("-" * 60)
        print(f"Subtotal       : Rs.{subtotal:.2f}")
        print(f"GST (5%)       : Rs.{gst:.2f}")
        print(f"Discount       : Rs.{discount:.2f}")
        print("-" * 60)
        print(f"FINAL AMOUNT   : Rs.{final_amount:.2f}")
        print("-" * 60)
        print("Loyalty Points Earned:", points)
        print("=" * 60)
        print("       Thank You! Visit SpiceHub Again!")
        print("=" * 60)

        # Save Order
        save_order(
            customer,
            order,
            subtotal,
            gst,
            discount,
            final_amount
        )
        break

    # Exit
    elif choice == "6":
        print("\nThank you for visiting SpiceHub!")
        break
    else:
        print("Invalid choice. Please try again.")