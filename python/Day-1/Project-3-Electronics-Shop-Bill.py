# Project-3-Electronics-shop-Bill

#--- Shop Info ---
shop_name = "Mehta Electronics"
customer = "Aryan"
gst_rate = 0.18
is_member = True 
discount = 0.05
discounted = 0

#--- Items Purchased ---
item1 = "Resistor 10kΩ"
item1_qty = 20
item1_price = 0.50

item2 = "LED Red"
item2_qty = 10
item2_price = 2.00

item3 = "Capacitor 100µF"
item3_qty = 5
item3_price = 8.50

# --- Bill Calculation ---
subtotal = (item1_qty * item1_price +
            item2_qty * item2_price +
            item3_qty * item3_price)

# Apply member discount if applicable
discount = subtotal * (1 - discount) if is_member else subtotal
total = discounted * (1 + gst_rate)

print("====", shop_name, "====")
print("Customer:", customer)
print("Member:", is_member)
print("--------------------------")
print("Subtotal: ₹", subtotal)
print("After Discount: ₹", discounted)
print("gst (18%): ₹", round(total - discounted, 2))
print("Total Amount: ₹", round(total, 2))
