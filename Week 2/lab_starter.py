class InventoryItem:
    """Represent one item stored in inventory."""

    def __init__(self, name, price, quantity, category):
        # TODO 1:
        name = "RitterSport"
        price = 5
        quantity= 1000
        category = "Chocolate"
        pass

    def inventory_value(self):
        """Return the total value of this inventory item."""
        return price * quantity
        pass

    def is_in_stock(self):
        """Return True when quantity is greater than zero."""
        if quantity > 0:
            return True
        else:
            return False
        pass

    def display_info(self):
        """Return a readable description of the item."""
        # TODO 4
        
        pass

    def restock(self, amount):
        """Increase the item's quantity by amount."""
        # CHALLENGE
        self.append()
        pass


def main():
    # Create at least three InventoryItem objects.

    # Example:
    # item1 = InventoryItem("Desk Lamp", 24.99, 4, "Home")
    item = InventoryItem("Desk", 50.00, 100, "Room")
    item1 = InventoryItem("") 
    # Print each item's:
    # - display information
    # - inventory value
    # - in-stock status

    pass


if __name__ == "__main__":
    main()
