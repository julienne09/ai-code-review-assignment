def calculate_average_order_value(orders):
    if not orders:
        return 0.0

    total = 0.0
    valid_count = 0

    for order in orders:
        if (
            isinstance(order, dict)
            and order.get("status") != "cancelled"
            and isinstance(order.get("amount"), (int, float))
        ):
            total += order["amount"]
            valid_count += 1

    if valid_count == 0:
        return 0.0

    return total / valid_count
