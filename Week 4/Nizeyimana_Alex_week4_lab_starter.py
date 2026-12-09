# Week 4 Lab - Property and Unit
# Composition and Object Relationships
#
# SCENARIO:
# Imagine a property-management system.
# One Property contains multiple Unit objects.
#
# Each Unit knows:
#   - its unit number
#   - number of bedrooms
#   - monthly rent
#   - whether it is occupied
#
# The Property should be able to:
#   - store Unit objects
#   - add new units
#   - count its units
#   - total the monthly rent
#   - find the units that are available
#
# IMPORTANT:
# This lab follows the SAME PATTERN as the Order / OrderItem demo.
#
# DEMO                         LAB
# ------------------------------------------------
# OrderItem                ->  Unit
# Order                    ->  Property
# self.items = []          ->  self.units = []
# add_item()               ->  add_unit()
# is_bulk()                ->  is_available()
# total()                  ->  total_monthly_rent()
# bulk_items()             ->  available_units()
# item_count()             ->  unit_count()
#
# If you get stuck, find the matching method in demo_solution.py.


class Unit:
    """Represent one rental unit."""

    def __init__(self, unit_number, bedrooms, monthly_rent, occupied):
        self.unit_number = unit_number
        self.bedrooms = bedrooms
        self.monthly_rent = monthly_rent

        # occupied tells us whether someone is currently living here:
        # True  = occupied / NOT available
        # False = empty / available
        self.occupied = occupied

    def is_available(self):
        """Return True when this unit is not occupied."""
        # TODO 1:
        # A unit is available when occupied is False.
        #
        # Hint:
        #   "not" reverses a Boolean value.
        #
        # Example:
        #   occupied = True  -> not occupied is False
        #   occupied = False -> not occupied is True
        #
        # Compare with OrderItem.is_bulk() in the demo.
        return not self.occupied 
    


class Property:
    """Represent a property that contains multiple Unit objects."""

    def __init__(self, address):
        self.address = address

        # TODO 2:
        # Create an empty list that will hold Unit objects.
        #
        # Compare with:
        #   self.items = []
        #
        # in the Order demo.
        self.units = []


    def add_unit(self, unit):
        """Add one Unit object to this property."""

        # TODO 3:
        # Add the complete Unit object to self.units.
        #
        # Hint:
        #   use .append(...)
        # 
        # Compare with Order.add_item().\
        self.units.append(unit)
        

    def total_monthly_rent(self):
        """Return the combined monthly rent of every unit."""

        # TODO 4:
        # Add up monthly_rent across every Unit object.
        #
        # Follow the SAME SHAPE as Order.total():
        #
        #   1. Start total at 0.
        #   2. Loop through self.units.
        #   3. Add each unit.monthly_rent to total.
        #   4. Return total.
        #
        # Notice:
        # We read unit.monthly_rent directly because the Unit
        # already stores that value. No extra calculation is needed.
        total = 0
        for unit in self.units:
            total = total + unit.monthly_rent

        return total

    
    def available_units(self):
        """Return a list of the Unit objects that are available."""

        # TODO 5:
        # Build and return a list containing only available Unit objects.
        #
        # Follow the SAME SHAPE as Order.bulk_items():
        #
        #   1. Create an empty list called available.
        #   2. Loop through self.units.
        #   3. Ask each Unit:
        #          unit.is_available()
        #   4. If True, append the WHOLE unit object.
        #   5. Return available.
        #
        # Important:
        #   append(unit)
        # NOT:
        #   append(unit.unit_number)

        available = []
        
        for unit in self.units:
            if unit.is_available():
                available.append(unit)

        return available

    def unit_count(self):
        """Return the number of Unit objects in this property."""

        # TODO 6:
        # Return the length of self.units.
        #
        # Compare with Order.item_count().
        return len(self.units)


    # ==================================================
    # OPTIONAL CHALLENGE 1
    # Complete only after TODOs 1-8 are working.
    # ==================================================
    #
    # Add a method:
    #
    #   vacant_monthly_rent()
    #
    # It should return the rent the property is losing
    # from units that are currently available.
    #
    # Hint:
    # This combines the pattern from:
    #   total_monthly_rent()
    # with the check from:
    #   available_units()


    # ==================================================
    # OPTIONAL CHALLENGE 2
    # Complete only after TODOs 1-8 are working.
    # ==================================================
    #
    # Add a method:
    #
    #   units_with_bedrooms(min_bedrooms)
    #
    # Return the Unit objects that have at least
    # min_bedrooms bedrooms.
    #
    # Hint:
    # Same pattern as available_units(), but your condition is:
    #
    #   unit.bedrooms >= min_bedrooms


def main():
    # Three Unit objects are provided.
    #
    # Remember:
    # False means available.
    # True means occupied.

    unit1 = Unit("101", 2, 1800, False)
    unit2 = Unit("102", 3, 2200, True)
    unit3 = Unit("103", 1, 1500, False)

    # The Property object is also provided.
    property1 = Property("1200 Main Street")


    # TODO 7:
    # Add all three Unit objects to property1.
    #
    # Compare with:
    #   order.add_item(keyboard)
    #
    # Then print:
    #   - property address
    #   - number of units
    #   - total monthly rent
    #
    # Example labels:
    #   Property:
    #   Number of units:
    #   Total monthly rent:
    property1.add_unit(unit1)
    property1.add_unit(unit2)
    property1.add_unit(unit3)

    print(f"Property: {property1.address}")
    print(f"Number of units: {property1.unit_count()}")
    print(f"Total monthly rent: ${property1.total_monthly_rent():,.2f}")



    # TODO 8:
    # Call property1.available_units().
    #
    # Loop through the returned Unit objects and print:
    #   - unit number
    #   - bedrooms
    #   - monthly rent
    #
    # Compare with the loop over order.bulk_items()
    # at the end of the demo.
    for unit in property1.available_units():
        print(
            f"Unit {unit.unit_number}: "
            f"{unit.bedrooms} bedroom(s), "
            f"${unit.monthly_rent:,.2f}/month"
        )

    # ==================================================
    # OPTIONAL CHALLENGE TESTS
    # Uncomment only after you complete the challenge methods.
    # ==================================================

    # print(
    #     f"Rent lost to vacancy: "
    #     f"${property1.vacant_monthly_rent():,.2f}"
    # )

    # print("Units with 2 or more bedrooms:")
    # for unit in property1.units_with_bedrooms(2):
    #     print(
    #         f"Unit {unit.unit_number}: "
    #         f"{unit.bedrooms} bedroom(s)"
    #     )


if __name__ == "__main__":
    main()