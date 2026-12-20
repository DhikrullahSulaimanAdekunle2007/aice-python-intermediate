total_discounts_given = 0


def calculate_discount(price, discount_percent):
    discount_amount = price * (discount_percent / 100)
    final_price = price - discount_amount
    return final_price


def apply_discount(price, discount_percent):
    global total_discounts_given

    discount_amount = price * (discount_percent / 100)
    total_discounts_given += discount_amount

    return price - discount_amount


print("Pure Function Results")
print(calculate_discount(10000, 10))
print(calculate_discount(20000, 15))
print(calculate_discount(15000, 20))

print("\nImpure Function Results")
print(apply_discount(10000, 10))
print(apply_discount(20000, 15))
print(apply_discount(15000, 20))

print(f"\nTotal discounts given: {total_discounts_given}")

print("\nObservation:")
print("The pure function only returns the discounted price without changing external data.")
print("The impure function also updates the global total_discounts_given variable.")
