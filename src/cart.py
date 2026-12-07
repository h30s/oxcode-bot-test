"""A tiny shopping cart, for the bot to review."""

PRICES = {"apple": 3, "banana": 2}


def total(items):
    """The cart's total: a count of each item times its price."""
    return sum(PRICES[name] * count for name, count in items.items())


def discount(total, code):
    # A 10% discount for members.
    if code == "MEMBER":
        return total * 0.9
    return total
