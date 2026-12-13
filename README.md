# SpiceHub Restaurant Order and Billing System Using Python

A small command-line restaurant ordering and billing application written in Python. It lets staff record a customer's order, calculate a bill with GST and eligible coupon discounts, award loyalty points, and append the order to a local report file.

## Features

- Select dine-in or takeaway orders
- Browse an eight-item menu and add or remove items from the cart
- Review the cart and calculate the subtotal
- Apply coupon codes when the subtotal meets the required minimum
- Add 5% GST and display the final bill in Indian rupees
- Award 1 loyalty point for each ₹100 of the final bill
- Save completed orders to `orders.txt`

## Requirements

- Python 3.8 or later
- No third-party packages are required

## Run

Clone or download the repository, open a terminal in the project directory, and run:

```bash
python main.py
```

On systems where Python 3 uses the `python3` command:

```bash
python3 main.py
```

Follow the prompts to enter customer details, choose an order type, add items, and generate a bill. The program saves the completed order in `orders.txt` in the current working directory.

## Menu

| ID | Item | Category | Price |
|---:|---|---|---:|
| 1 | Paneer Tikka | Starter | ₹220 |
| 2 | Veg Manchurian | Starter | ₹180 |
| 3 | Paneer Butter Masala | Main Course | ₹280 |
| 4 | Dal Tadka | Main Course | ₹190 |
| 5 | Butter Naan | Bread | ₹50 |
| 6 | Veg Biryani | Rice | ₹240 |
| 7 | Cold Coffee | Beverage | ₹120 |
| 8 | Gulab Jamun | Dessert | ₹90 |

## Coupons

Enter a code at the bill prompt. Eligibility is based on the order subtotal:

| Code | Discount | Minimum subtotal |
|---|---:|---:|
| `SAVE100` | ₹100 off | ₹1,000 |
| `SAVE200` | ₹200 off | ₹2,000 |
| `FOOD10` | 10% off | ₹1,500 |

Coupon codes are case-insensitive. The bill adds 5% GST to the subtotal and subtracts any eligible discount.

## Project files

- `main.py` — interactive application and bill display
- `menu.py` — menu data and menu display
- `order.py` — cart operations and subtotal calculation
- `customer.py` — customer details and loyalty points
- `billing.py` — GST, coupon discount, and total calculation
- `reports.py` — appends completed order details to `orders.txt`

## Order history

`orders.txt` is created automatically when the first order is completed. It is a plain-text append-only log; each saved order includes its timestamp, customer details, items, subtotal, GST, discount, and final amount.
