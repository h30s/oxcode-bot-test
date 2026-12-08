from src.cart import discount

# Existing behavior should still work
assert discount(100, "MEMBER") == 100 * 0.9
assert discount(100, "NONMEMBER") == 100

# Long-standing members should not get negative totals
assert discount(100, "MEMBER", member_since_years=18) == 0
assert discount(100, "MEMBER", member_since_years=20) == 0

# Short-standing members should get reduced totals
assert discount(100, "MEMBER", member_since_years=5) == 50

print("All tests passed.")
