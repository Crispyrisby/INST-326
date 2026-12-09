class Cars:
    def __init__(self, name, price, quantity):
        # TODO: store attributes
        self.name = name
        self.price = price
        self.quantity = quantity
        
    def inventory_value(self):
        # TODO
        return self.price * self.quantity
        
    def is_in_stock(self):
        # TODO
        return self.quantity > 0
        
    def display_info(self):
        # TODO
        return (
                    f"{self.name}: ${self.price:.2f}, "
                    f"quantity = {self.quantity}"
                )
        

def main():
    # TODO: create two Product objects
    # TODO: access attributes and call methods
    # TODO: place objects in a list and loop through them
    # Create Product objects.
    Lexus = Cars("Lexus", 80000.00, 75)
    Toyota = Cars("Toyota", 25000.00, 30)

    # Access attributes 
    print(Lexus.name)
    print(Lexus.price)
    print(Lexus.quantity)

    print()

    # Calling methods
    print(Lexus.display_info())
    print(f"Inventory value: ${Lexus.inventory_value():,.2f}")
    print(f"In stock: {Lexus.is_in_stock()}")

    print()

    print(Toyota.display_info())
    print(f"Inventory value: ${Toyota.inventory_value():,.2f}")
    print(f"In stock: {Toyota.is_in_stock()}")

    print()

    # Objects stored in a list
    products = [Lexus, Toyota]

    # This is the loop to display info for each product
    print("All products:")
    for product in  products:
        print(product.display_info())
        
if __name__ == "__main__":
    main()