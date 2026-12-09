# INST326 - Week 5 Homework
# Testing and Debugging with pytest
#
# Run from this homework folder:
#     python -m pytest test_property_homework.py -v
#
# Your job:
#   1. Complete the five tests below.
#   2. Run pytest.
#   3. After all five tests are written, THREE should fail.
#   4. Use those failures as clues.
#   5. Fix property_app.py.
#   6. Rerun until all five tests pass.
#
# Reminder:
#     Build -> Call -> Assert

import pytest

from property_app import Property, Unit


def test_unit_is_available_when_not_occupied():
    """
    TODO 1 - Boolean test

    Requirement:
    A Unit is available when occupied is False.

    Hint:
    - Create a Unit with occupied=False.
    - Call is_available().
    - The expected result should be True.
    """
    unit = Unit(unit_number="101", bedrooms= 2, monthly_rent= 1500, occupied= False)
    availability = unit.is_available
    assert availability is True

    raise NotImplementedError("TODO 1: write this test")


def test_property_total_monthly_rent_adds_unit_rents():
    """
    TODO 2 - Objects working together

    Requirement:
    total_monthly_rent() should add the monthly rent
    of every Unit in the Property.

    Use:
        Unit 101 -> monthly rent 1800
        Unit 102 -> monthly rent 2200

    Hint:
    - Create a Property.
    - Create and add both Unit objects.
    - Work out the expected total yourself.
    - Then assert that total_monthly_rent() matches it.
    """

    prop = Property(name="Apex Apartments")
    unit1 = Unit(unit_number="101", bedrooms=1, monthly_rent=1800)
    unit2 = Unit(unit_number="102", bedrooms=2, monthly_rent=2200)
    prop.add_unit(unit1)
    prop.add_unit(unit2)

    total_rent = prop.total_monthly_rent()
    assert total_rent == 4000

    raise NotImplementedError("TODO 2: write this test")


def test_empty_property_total_rent_is_zero():
    """
    TODO 3 - Empty case

    Requirement:
    A Property with no Unit objects should have a
    total monthly rent of 0.

    Hint:
    - Create a Property.
    - Do not add any units.
    - Call total_monthly_rent().
    """

    prop = Property(name="Empty Estate")
    total_rent = prop.total_monthly_rent()
    assert total_rent == 0
    raise NotImplementedError("TODO 3: write this test")


def test_unit_rejects_negative_rent():
    """
    TODO 4 - Expected error

    Requirement:
    A negative monthly rent is invalid.

    Hint:
    Use the same pattern from class:

        with pytest.raises(ValueError):
            ...
    """
    with pytest.raises(ValueError):
        Unit(unit_number="101", bedrooms=1, monthly_rent=-500)
    raise NotImplementedError("TODO 4: write this test")


def test_unit_rejects_negative_bedrooms():
    """
    TODO 5 - Expected error

    Requirement:
    A negative number of bedrooms is invalid.

    Hint:
    This uses the same pytest.raises() pattern as TODO 4.
    """
    with pytest.raises(ValueError):
        Unit(unit_number="101", bedrooms=-1, monthly_rent=1200)
    raise NotImplementedError("TODO 5: write this test")


# ------------------------------------------------------------
# AFTER ALL FIVE TESTS ARE WRITTEN
# ------------------------------------------------------------
#
# Run pytest and read the failures.
#
# For a wrong value:
#   - What did the test expect? The test expected for occupied to come back as true and it did not
#   - What did the program return? the program returns is a occupied unit as available
#   - Where could that wrong value have come from? is.available return self.occpuied and it should be returnign return not self.occpuied
#
# For:
#     DID NOT RAISE ValueError
#
# ask:
#   - What invalid value was accepted? a negative number
#   - Which validation check may be missing? the conditional checker in the Unit class
#
# If the test correctly describes the requirement,
# fix the application code — not the test.
#
#
# OPTIONAL CHALLENGE
#
# 1. Write a test showing that zero bedrooms is allowed.
# 2. Write a test showing that an occupied unit is NOT available.
