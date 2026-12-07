"""A tiny shopping cart, for the bot to review."""

PRICES = {"apple": 3, "banana": 2}


def total(items):
    """The cart's total: a count of each item times its price."""
    return sum(PRICES[name] * count for name, count in items.items())


def discount(total, code, member_since_years=0):
    # A 10% discount for members, and 5% more for each year they have stayed.
    if code == "MEMBER":
        return total * (0.9 - 0.05 * member_since_years)
    return total
