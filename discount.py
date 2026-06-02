def calculate_discount(price, discount_percentage):
    if price is None or discount_percentage is None:
        raise ValueError("Inputs cannot be None")

    if not isinstance(price, (int, float)):
        raise TypeError("Price must be a number")

    if not isinstance(discount_percentage, (int, float)):
        raise TypeError("Discount must be a number")

    if price < 0:
        raise ValueError("Price cannot be negative")

    if discount_percentage < 0:
        raise ValueError("Discount cannot be negative")

    if discount_percentage > 100:
        raise ValueError("Discount cannot exceed 100")

    return price - (price * discount_percentage / 100)