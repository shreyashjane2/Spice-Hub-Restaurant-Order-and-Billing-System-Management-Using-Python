# menu

menu  = {
    1: {"name": "Paneer Tikka", "price":220,"category": "Starter"},
    2: {"name": "Veg Manchurian", "price":180,"category": "Starter"},
    3: {"name": "Paneer Butter Masala", "price":280,"category": "Main Course"},
    4: {"name": "Dal Tadka", "price":190,"category": "Main Course"},
    5: {"name": "Butter Naan", "price":50,"category": "Bread"},
    6: {"name": "Veg Biryani", "price":240,"category": "Rice"},
    7: {"name": "Cold Coffee", "price":120,"category": "Beverage"},
    8: {"name": "Gulab Jamun", "price":90,"category": "Dessert"}
}

def display_menu():
    print("\n"+ "=" * 55)
    print("             SIPCEHUB MENU")
    print( "=" * 55)
    print(f"{'ID':<5}{'Item':<25}{'Category':<15}{'Price'}")
    print("-" * 55)

    for item_id, details in menu.items():
        print(
            f"{item_id:<5}"
            f"{details['name']:<25}"
            f"{details['category']:<15}"
            f"Rs.{details['price']}"
        )

print("=" * 55)