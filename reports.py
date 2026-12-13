# reports.py

from datetime import datetime

def save_order(customer, order, subtotal, gst, discount, final_amount):
    try:
        with open("orders.txt", "a", encoding="utf-8") as file:
            file.write("\n")
            file.write("=" * 50 + "\n")
            file.write("Date: " + str(datetime.now()) + "\n")
            file.write("Customer: " + customer.name + "\n")
            file.write("Mobile: " + customer.mobile + "\n")
            file.write("-" * 50 + "\n")
            for item in order.cart.values():
                amount = item["price"] * item["quantity"]
                file.write(
                    f"{item['name']} | "
                    f"{item['quantity']} | "
                    f"{amount}\n"
                )
            file.write("-" * 50 + "\n")
            file.write(f"Subtotal: {subtotal}\n")
            file.write(f"GST: {gst}\n")
            file.write(f"Discount: {discount}\n")
            file.write(f"Final Amount: {final_amount}\n")
            file.write("=" * 50 + "\n")
        print("\nOrder saved successfully.")
    except Exception as error:
        print("Error while saving order:", error)