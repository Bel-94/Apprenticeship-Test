from typing import List, Dict


def total_revenue(sales: List[Dict]) -> int:
    """
    Calculate total revenue from list of sales items.
    Each dict contains 'price' and 'quantity'.
    Returns integer total (or float if prices can be non-integer).
    """
    total = 0
    for entry in sales:
        total += entry['price'] * entry['quantity']
    return total


if __name__ == "__main__":
    data = [
      {"item": "Pen", "price": 20, "quantity": 3},
      {"item": "Book", "price": 200, "quantity": 2},
      {"item": "Bag", "price": 800, "quantity": 1}
    ]
    print("Total revenue:", total_revenue(data))  # expected 1260
