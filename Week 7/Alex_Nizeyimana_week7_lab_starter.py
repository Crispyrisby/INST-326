# Week 7 Lab - PropertyListing
# Same Pythonic OOP pattern as the Product demo.

from dataclasses import dataclass, field


# TODO 1: Turn this into a dataclass by adding @dataclass above it.
@dataclass
class PropertyListing:
    """Represent a real-estate listing."""

    # TODO 2: List the fields with type hints:
    # address: str, city: str, bedrooms: int,
    # bathrooms: float, listing_price: float
    address: str
    city: str
    bedrooms: int
    bathrooms: float
    listing_price: float


    # TODO 3: Add a features field so each listing has its own list:
    # features: list[str] = field(default_factory=list)
    # Compare with tags in the demo.
    features: list[str] = field(default_factory=list)

    def __post_init__(self):
        """Validate listing data after initialization."""
        # TODO 4: Reject an empty address, an empty city, a negative
        # bedroom count, a negative bathroom count, and a negative price.
        # Compare with Product.__post_init__().
        pass
        if not self.address.strip():
            raise ValueError("Address cannot be empty.")
        if not self.city.strip():
            raise ValueError("City cannot be empty.")
        self.address = self.address.strip()
        self.city = self.city.strip()

        if self.bedrooms < 0:
            raise ValueError("Bedroom(s) cannot be negative.")
        if self.bathrooms < 0:
            raise ValueError("Bathroom(s) cannot be negative.")
        if self.listing_price < 0:
            raise ValueError("Listing price cannot be negative.")
        


    def price_per_bedroom(self) -> float:
        """Return listing price divided by bedroom count."""
        # TODO 5: Return listing_price / bedrooms, with a return type hint.
        # A studio listing has 0 bedrooms, so decide what to return
        # before dividing.
        if self.bedrooms == 0:
            return 0.0
        return (self.listing_price / self.bedrooms)
        pass

    def add_feature(self, feature: str) -> None:
        """Add one feature to the listing."""
        # TODO 6: Append the feature. Add type hints like Product.add_tag().
        self.features.append(feature)
        pass


# --------------------------------------------------
# CHALLENGE 1 (optional)
# Add summary() to the class, returning one readable line:
# 1200 Main Street, Rockville | 3 bed / 2.5 bath | $525,000
# --------------------------------------------------


# --------------------------------------------------
# CHALLENGE 2 (optional)
# Add a status field that defaults to "active" without using
# field(). A plain default value is enough:
#     status: str = "active"
# Python is strict about where a field with a default may appear.
# If you get an error, read it and move the field.
# --------------------------------------------------


def main():
    # TODO 7: Create one valid listing, print the object, and print
    # its price per bedroom.

    listing1 = PropertyListing("1234 Roadway Ave", "Rockville", 3, 2.5, 2530.00 )
    listing3 = PropertyListing("423 Washington Blvd", "Gaithersburg", 2, 1, 1200.00 )
    listing4 = PropertyListing("932 Lakeview St", "Silver Spring", 0, 1, 850.00 )
    
    print(listing1)
    print(listing3)
    print(listing4)

    print(f"Property value: ${listing1.price_per_bedroom():,.2f}")
    print(f"Property value: ${listing3.price_per_bedroom():,.2f}")
    print(f"Property value: ${listing4.price_per_bedroom():,.2f}")

    # TODO 8: Add two features and print the features list.
    listing3.add_feature("Patio")
    listing3.add_feature("Street view")
    
    print(listing1.features)
    print(listing3.features)
    print(listing4.features)

    # TODO 9: Create a second listing with the same values as the
    # first, then print listing1 == listing2 and listing1 is listing2.
    # Do this before adding features to either one.

    listing2 = PropertyListing("1234 Roadway Ave", "Rockville", 3, 2.5, 2530.00 )

    print(listing1 == listing2)  # True: same values
    print(listing1 is listing2)

    pass


if __name__ == "__main__":
    main()
