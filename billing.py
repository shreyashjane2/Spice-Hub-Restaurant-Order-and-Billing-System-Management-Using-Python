# billing

def calculate_bill(subtotal,coupon_code=""):
    gst_rate = 5  
    gst = subtotal * gst_rate / 100
    discount = 0 
    coupon_code = coupon_code.upper()

    if coupon_code == "SAVE100" and subtotal >=1000:
        discount = 100
    elif coupon_code == "SAVE200" and subtotal >= 2000:
        discount = 200 
    elif coupon_code == "FOOD10" and subtotal >= 1500:
        discount = subtotal * 0.10

    final_amount = subtotal + gst - discount
    return gst, discount,final_amount