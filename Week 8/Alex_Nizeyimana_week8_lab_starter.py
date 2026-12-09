# Week 8 Lab - Discount Strategy
# Same refactoring as the shipping demo, applied to discounts.
#
# Objective:
# Refactor the working discount if/elif logic into the Strategy Pattern.
# Each discount rule becomes its own class, while the expected behavior stays the same.


class CartItem:
    """Represent one item in a shopping cart."""

    def __init__(self, name, unit_price, quantity):
        self.name = name
        self.unit_price = unit_price
        self.quantity = quantity

    def line_total(self):
        """Return the cost for this cart item."""
        return self.unit_price * self.quantity

# ==================================================
# STEP 1: DEFINE THE COMMON CONTRACT
# ==================================================

# TODO 1:
# Create DiscountStrategy.
# It should define calculate(self, subtotal).
# The base method should raise NotImplementedError.
#
# Compare with ShippingStrategy from the demo.
class DiscountStrategy:
    def calculate(self, subtotal):
        raise NotImplementedError("Subclasses must implement calculate().")

# ==================================================
# STEP 2: TURN EACH BRANCH INTO A STRATEGY CLASS
# ==================================================

# TODO 2:
# Create NoDiscount(DiscountStrategy).
# calculate(subtotal) should return 0.
#
# This replaces the "none" branch.

class NoDiscount(DiscountStrategy):
    def calculate(self, subtotal):
        return 0
    
# TODO 3:
# Create PercentageDiscount(DiscountStrategy).
# Store percent in __init__.
# calculate(subtotal) should return:
# subtotal * percent / 100
#
# This strategy needs its own setting: percent.
class PercentageDiscount(DiscountStrategy):
    def __init__(self, percent):
        self.percent = percent

    def calculate(self, subtotal):
        return subtotal * self.percent / 100


# TODO 4:
# Create FlatDiscount(DiscountStrategy).
# Store amount in __init__.
# calculate(subtotal) should return the flat amount,
# but the discount must never be larger than the subtotal.
#
# This replaces the "flat" branch.
class FlatDiscount(DiscountStrategy):
    def __init__(self, amount):
        self.amount = amount

    def calculate(self, subtotal):
        return min(self.amount, subtotal)
        
        
# ==================================================
# STEP 3: MAKE SHOPPINGCART USE A STRATEGY
# ==================================================

# TODO 5:
# Refactor ShoppingCart so:
#
# 1. __init__ takes discount_strategy
# 2. self.discount_strategy stores that strategy object
# 3. discount_amount() calls:
#       self.discount_strategy.calculate(self.subtotal())
# 4. discount_amount() no longer takes discount_type
# 5. final_total() no longer takes discount_type
#
# Main idea:
# ShoppingCart should stop deciding WHICH discount rule to use.
# It should ask the strategy object to calculate the discount.
class ShoppingCart:
    def __init__(self, discount_strategy):
        self.discount_strategy = discount_strategy
        self.items = []
    
    def add_item(self, item):
        self.items.append(item)

    def subtotal(self):
        total = 0
        for item in self.items:
            total = total + item.line_total()
        return total

    def discount_amount(self):
        return self.discount_strategy.calculate(self.subtotal())

    def final_total(self):
        return self.subtotal() - self.discount_amount()
# ==================================================
# STEP 4: BUILD CARTS WITH DIFFERENT STRATEGIES
# ==================================================

# TODO 6:
# Write build_sample_cart(discount_strategy).
#
# It should:
# - create a ShoppingCart using the strategy
# - add the same sample items
# - return the cart
#
# Compare with build_sample_order() from the demo.

def build_sample_cart(discount_strategy):
    cart = ShoppingCart(discount_strategy)

    # These are separate OrderItem objects stored inside the Order.
    cart.add_item(CartItem("Backpack", 49.99, 1))
    cart.add_item(CartItem("Notebook", 4.99, 3))

    return cart

# ==================================================
# OPTIONAL CHALLENGE
# ==================================================

# Add PercentageOverThreshold(percent, threshold).
# It gives the percentage discount only when the subtotal
# reaches the threshold, and 0 otherwise.
#
# This is similar to FreeShippingOverThreshold:
# the strategy owns both its settings and its decision logic.


def main():
    # BEFORE REFACTORING:
    # Run this first and observe the results.
    # After completing the Strategy classes, replace this section in TODO 7.

    # TODO 7:
    # AFTER REFACTORING:
    #
    # Replace the calls above with a list of carts.
    # Give each cart a different strategy object.
    # Then loop through the carts and print:
    # - subtotal
    # - discount amount
    # - final total
    #
    # The loop should NOT check which strategy a cart is using.
    # It should treat every cart the same way.
    carts = [
        build_sample_cart(NoDiscount()),
        build_sample_cart(PercentageDiscount(10)),  # 10% discount matching original behavior
        build_sample_cart(FlatDiscount(15))         # $15 flat discount matching original behavior
    ]

    for idx, cart in enumerate(carts, start=1):
        strategy_name = cart.discount_strategy.__class__.__name__
        print(f"--- Cart #{idx} ({strategy_name}) ---")
        print(f"Subtotal:        ${cart.subtotal():.2f}")
        print(f"Discount Amount: ${cart.discount_amount():.2f}")
        print(f"Final Total:     ${cart.final_total():.2f}\n")

if __name__ == "__main__":
    main()
