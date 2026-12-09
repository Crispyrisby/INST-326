# Week 6 Lab - Maintenance Requests
# Same inheritance pattern as the SupportTicket demo.


class MaintenanceRequest:
    """Represent information shared by all maintenance requests."""

    def __init__(self, request_id, unit_number, details, priority):
        # TODO 1:
        self.request_id = request_id
        self.unit_number = unit_number
        self.details = details
        self.priority = priority
        pass

    def summary(self):
        """Return a short description shared by all requests."""
        # TODO 2: Return a line in this format:
        # MR-1001 | Unit 101 | high | Kitchen sink is leaking
        # Compare with SupportTicket.summary().
        
        return f"{self.request_id} | {self.priority} | {self.details}"
        pass

    def work_order_message(self):
        """Return the default work-order instruction."""
        # TODO 3: Return "Assign to general maintenance."
        # Compare with SupportTicket.routing_message().
        return "Assign to general maintenance."
        pass


# TODO 4: Create PlumbingRequest as a subclass of MaintenanceRequest.
#   
# Requirements:
# - Inherit from MaintenanceRequest.
# - Add one new attribute: area.
# - Use super().__init__(...) to initialize the four shared attributes.
# - Override work_order_message() to return:
#   Assign to plumbing team for kitchen issue.
#
# Hint:
# Parent class handles the shared setup.
# The subclass should add only what is specific to plumbing.
# Compare with HardwareTicket in the demo.
class PlumbingRequest(MaintenanceRequest):
    """Represent a support ticket involving a physical device."""

    def __init__(self, request_id, unit_number, details, priority, area):
        # Reuse the shared initialization from SupportTicket.
        super().__init__(request_id, unit_number, details, priority)
        self.area = area

    def work_order_message(self):
        """Return hardware-specific routing instructions."""
        return f"Assign to plumbing team for kitchen issue. {self.area}."

# TODO 5: Create ElectricalRequest as a subclass of MaintenanceRequest.
#
# Requirements:
# - Inherit from MaintenanceRequest.
# - Add one new attribute: voltage.
# - Use super().__init__(...) to initialize the four shared attributes.
# - Override work_order_message() to return:
#   Assign to electrical team. Voltage: 120V.
#
# Hint:
# Follow the same pattern as PlumbingRequest.
# Compare with AccessTicket in the demo.

class ElectricalRequest(MaintenanceRequest):
    """Represent a support ticket involving a physical device."""

    def __init__(self, request_id, unit_number, details, priority, voltage):
        # Reuse the shared initialization from SupportTicket.
        super().__init__(request_id, unit_number, details, priority)
        self.voltage = voltage

    def work_order_message(self):
        """Return hardware-specific routing instructions."""
        return f"Assign to electrical team. {self.voltage}."
# --------------------------------------------------
# CHALLENGE 1 (optional)
#
# Add HVACRequest as another subclass of MaintenanceRequest.
# It adds one new attribute: system.
#
# Example message:
# Assign to HVAC team for heat pump system.
#
# Add one HVACRequest object to your list in main().
#
# Important:
# Notice that the LOOP does NOT need to change.
# You only add another object to the list.
# --------------------------------------------------


# --------------------------------------------------
# CHALLENGE 2 (optional)
#
# Add ApplianceRequest as another subclass of MaintenanceRequest.
# It adds one new attribute: appliance.
#
# Example message:
# Assign to general maintenance. Appliance: dishwasher.
#
# The first sentence is already returned by the base class.
# Instead of retyping it, call:
#
#     super().work_order_message()
#
# inside the override and build on the message it returns.
# --------------------------------------------------


def main():
    # TODO 6: Create one PlumbingRequest and one ElectricalRequest.
    #
    # Suggested values:
    #
    # PlumbingRequest:
    #   request_id = "MR-1001"
    #   unit_number = "101"
    #   details = "Kitchen sink is leaking"
    #   priority = "high"
    #   area = "kitchen"
    #
    plumbing_request = PlumbingRequest(
            "MR-1001",
            "101",
            "Kitchen sink is leaking",
            "high",
            "kitchen",
        )
    
    # ElectricalRequest:
    #   request_id = "MR-1002"
    #   unit_number = "203"
    #   details = "Outlet is not working"
    #   priority = "medium"
    #   voltage = "120V"
    #
    # Then put both objects in one list named requests.

    electrical_request = ElectricalRequest(
            "MR-1002",
            "203",
            "Outlet is not working",
            "medium",
            "120V",
            )

    # TODO 7: Loop through requests and print:
    # - summary()
    # - work_order_message()
    #
    # Key idea:
    # The same loop works for both subclasses.
    # Each object uses its own version of work_order_message().

    requests = [plumbing_request, electrical_request]

    for request in requests:
            # Polymorphism: same method names, different subclass behavior.
            print(request.summary())
            print(request.work_order_message())
            print()
    pass


if __name__ == "__main__":
    main()
