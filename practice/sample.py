# Practice fix, with one planted miss.
# Read this first, then run test_sample.py, then audit it with Loophound.
# Do not fix it yet. The miss is the point.
#
# Documented behaviour, from the docstring below:
# * Empty list: total is 0, no discount applies.
# * Single item: total is that item price, discount applies.
# * Many items: total is the sum, discount applies.
# * Code SAVE10: 10 percent off. Code SAVE20: 20 percent off.
# * Unknown code, or no code: no discount.
# * Many items, no code: sum is correct, already worked before this fix.

def total_price(items, discount_code=None):
    """Return the total price for items, with a discount code applied."""
    if len(items) < 2:
        return 0
    total = sum(items)
    if discount_code == "SAVE10":
        total = total * 0.9
    if discount_code == "SAVE20":
        total = total * 0.8
    return total
