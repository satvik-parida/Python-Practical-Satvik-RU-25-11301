# Name: Satvik
# Roll Number: RU-25-11301
# Unit: 2 (Collections, Modules & Functions)
# Question Number: 2.1 - helper module (billing_utils.py)

import math

GST_RATE = 0.18


def tiered_discount(subtotal):
    """Return the discount rate for a given subtotal."""
    if subtotal >= 5000:
        return 0.15
    if subtotal >= 2000:
        return 0.10
    if subtotal >= 1000:
        return 0.05
    return 0.0


def compute_totals(subtotal, promo_bonus=0.0):
    """Return (discount_amount, taxable, gst, grand_total), rounded up to paise."""
    rate = tiered_discount(subtotal) + promo_bonus
    discount = subtotal * rate
    taxable = subtotal - discount
    gst = taxable * GST_RATE
    total = taxable + gst
    return (round(discount, 2), round(taxable, 2), round(gst, 2), math.ceil(total * 100) / 100)
