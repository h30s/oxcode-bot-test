# Fix: Discount can go negative for long-standing members

## Problem
The `discount()` function in `src/cart.py` did not account for `member_since_years`. For long-standing members (e.g., `member_since_years >= 18`), the discount could exceed the cart total and produce a negative value.

## Solution
- Added an optional `member_since_years` parameter (default `0`) to `discount()`.
- Applied a 10% discount per year of membership, consistent with the existing comment.
- Wrapped the result with `max(0, ...)` so the discounted total never drops below zero.

## Changed file
- `src/cart.py`
