# INST326 - Week 5 Homework Application
#
# This application contains THREE defects.
#
# Do not begin by hunting through the code for them.
# First complete the tests in test_property_homework.py.
# Then run pytest and use the failures as clues.


class Unit:
    """Represent one rental unit."""

    def __init__(self, unit_number, bedrooms, monthly_rent, occupied):
        if not unit_number.strip():
            raise ValueError("Unit number cannot be empty.")

        if monthly_rent < 0:
            raise ValueError("Monthly rent cannot be negative.")
        
        if bedrooms < 0:
            raise ValueError("Bedrooms cannot be negative.")

        self.unit_number = unit_number.strip()
        self.bedrooms = bedrooms
        self.monthly_rent = monthly_rent
        self.occupied = occupied


    def is_available(self):
        """Return True when this unit is not occupied."""
        return self.occupied


class Property:
    """Represent a property that contains multiple Unit objects."""

    def __init__(self, address):
        if not address.strip():
            raise ValueError("Address cannot be empty.")

        self.address = address.strip()
        self.units = []

    def add_unit(self, unit):
        """Add one Unit object to the property."""
        self.units.append(unit)

    def total_monthly_rent(self):
        """Return the combined monthly rent of all units."""
        total = 0

        for unit in self.units:
            total = total + unit.bedrooms

        return total

    def unit_count(self):
        """Return the number of Unit objects."""
        return len(self.units)
