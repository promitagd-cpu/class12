print("==== Grocery billing queue ====")

low_price_items = 0
medium_price_items = 0
high_price_items = 0

customers_served = 0
total_sales = 0
billing = True

while billing :
    name = input("Enter customer name: ")
    item_count = int(input(f"Hello {name}!How many items are you buying?"))

    if item_count <= 0 :
        print ("invalid item count.Enter again: ")
        continue

    print (f"\nBilling items for {name} :  ")
    customer_total = 0
    item_number = 1

    while item_number <= item_count:
        item_name = input(f"  Item {item_number} name: ").strip()
        if not item_name:
            print("  Invalid item name. Please try again.")
            continue

        while True:
            try:
                quantity = int(input("  Quantity: "))
                if quantity <= 0:
                    raise ValueError
                break
            except ValueError:
                print("  Invalid quantity. Enter a whole number greater than zero.")

        while True:
            try:
                price = float(input("  Price per item: "))
                if price < 0:
                    raise ValueError
                break
            except ValueError:
                print("  Invalid price. Enter a non-negative number.")

        item_total = quantity * price
        customer_subtotal += item_total

        if price < 10:
            low_price_items += quantity
        elif price <= 50:
            medium_price_items += quantity
        else:
            high_price_items += quantity

        print(f"  {item_name}: ${item_total:.2f}")
        item_number += 1

    tax = customer_subtotal * 0.05
    final_price = customer_subtotal + tax
    total_sales += final_price
    customers_served += 1

    print(f"Subtotal: ${customer_subtotal:.2f}")
    print(f"Tax (5%): ${tax:.2f}")
    print(f"Final price: ${final_price:.2f}\n")

print("==== Queue summary ====")
print(f"Customers served: {customers_served}")
print(f"Total sales: ${total_sales:.2f}")
print(f"Low-price items: {low_price_items}")
print(f"Medium-price items: {medium_price_items}")
print(f"High-price items: {high_price_items}")

