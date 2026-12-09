import re


"""
Scenario:

Imagine a user submits a service request to an IT/service desk.

Each request has:
- a request ID, such as SR-1024
- a description of the problem
- a category, such as hardware or access
- a status, such as open or in_progress

Your job is to complete the ServiceRequest class so it:
1. checks important data before saving it,
2. rejects invalid values with ValueError,
3. keeps checking status when it changes later.

This lab follows the same pattern as the SupportTicket demo:

SupportTicket          ServiceRequest
--------------------------------------
title              ->  description
requester_email    ->  request_id
priority           ->  status
summary()          ->  summary()

Use the demo as your reference. The goal is to recognize the same pattern
and apply it to a new class.
"""

# Request IDs should look like: SR-1234
REQUEST_ID_PATTERN = r"SR-\d{4}"


class ServiceRequest:
    """Represent a service request with validated data."""

    def __init__(self, request_id, description, category, status):

        # TODO 1 — Validate description
        # A description cannot be empty or only spaces.
        # Hint:
        #   - Use .strip()
        #   - If it is empty, raise:
        #       ValueError("Description cannot be empty.")
        # Similar to the title check in the SupportTicket demo.
        self.description =description.strip()
        if not description.strip():
            raise ValueError("Description cannot be empty")
        pass

        # TODO 2 — Validate request_id
        # The request ID must follow this format:
        #     SR-1234
        # Examples:
        #     SR-1024  -> valid
        #     1024     -> invalid
        #     SR-12    -> invalid
        #
        # Hint:
        #   - Use re.fullmatch(REQUEST_ID_PATTERN, request_id)
        #   - If it does not match, raise:
        #       ValueError("Request ID must use the format SR-1234.")
        # Similar to the email-pattern check in the SupportTicket demo.
        ID_Pattern = r"[^-\s]+-[^-\s]+"
        if not re.fullmatch(ID_Pattern, request_id):
            raise ValueError("Request ID must use the format SR-1234.")
        pass

        # These values passed the checks, so save them in the object.
        self.request_id = request_id
        self.description = description.strip()

        # CORE LAB:
        # For now, simply save category.
        # Category validation is OPTIONAL CHALLENGE 1 below.
        self.category = category

        # IMPORTANT:
        # Set self.status, not self._status.
        # This automatically runs the status setter below,
        # so the status is checked before it is saved.
        self.status = status

    # PROPERTY / GETTER
    # Outside code can read:
    #     request1.status
    #
    # The actual value is saved internally in:
    #     self._status
    @property
    def status(self):
        """Return the current request status."""
        return self._status
        # TODO 3 — Return the internally saved status.
        #
        # Hint:
        #   return self._status
        pass

    # SETTER
    # This runs automatically whenever we do:
    #     self.status = ...
    # or:
    #     request1.status = ...
    #
    # It checks the new value before saving it.
    @status.setter
    def status(self, new_status):
        """Check a new status before saving it."""
        allowed_status = {"open", "in_progress", "closed"}
        normalized_status = new_status.lower() # OPEN, Open, open will be all considered the same

        if normalized_status not in allowed_status:
            raise ValueError("Status must be open, in_progress, or closed.")
        self._status = normalized_status

        # TODO 4 — Validate status
        #
        # Allowed values:
        #     open
        #     in_progress
        #     closed
        #
        # Steps:
        #   1. Create a set of the allowed statuses.
        #   2. Convert new_status to lowercase.
        #   3. If the value is not allowed, raise:
        #        ValueError("Status must be open, in_progress, or closed.")
        #   4. If valid, save it in self._status.
        
        #
        # Similar to the priority setter in the SupportTicket demo.
        pass

    def summary(self):
        """Return a short readable description of the request."""
        return (
            f"{self.request_id} | "
            f"{self.category} | "
            f"{self.status} | "
            f"{self.description}" 
        )
        # TODO 5 — Return a readable string containing:
        # request_id, category, status, and description.
        #
        # Example:
        # SR-1024 | hardware | open | Laptop will not connect to Wi-Fi
        pass

    # OPTIONAL CHALLENGE 2
    def close(self):
        """Close this request."""
        # Change status to "closed".
        # Use the public status property so the setter still runs.
        #
        # Hint:
        #   self.status = "closed"
        pass


def main():

    # This first valid object is provided for you.
    request1 = ServiceRequest(
        "SR-1024",
        "Laptop will not connect to Wi-Fi",
        "hardware",
        "open",
    )

    print(request1.summary())
    print()

    # TODO 6 — Create a second valid ServiceRequest object.
    #
    # Use DIFFERENT valid values.
    # You may follow this structure:
    #
    request2 = ServiceRequest(
        "SR-8394",
         "Laptop will not connect to Wi-Fi",
         "hardware",
         "closed",
     )
    #
    # Then print request2.summary().
    print(request2.summary())
    print()

    # TODO 7 — Update request1's status.
    request1.status ="in_progress"
    print(request1.summary())
    # Change it to:
    #     "in_progress"
    #
    # Then print request1.summary() again.
    #
    # Remember: assigning to request1.status automatically
    # runs the setter.


    # --------------------------------------------------
    # VALIDATION TESTING
    # Complete TODOs 1–7 first.
    # Then uncomment ONE example at a time and run the program.
    # --------------------------------------------------

    # Invalid request ID
    # ServiceRequest(
    #     "1024",
    #     "Printer issue",
    #     "hardware",
    #     "open",
    # )
    request3 = ServiceRequest(
            "1024",
             "Printer issue",
             "hardware",
             "open",
         )
    print(request3.summary())
    print()
    # Empty description
    # ServiceRequest(
    #     "SR-1001",
    #     "",
    #     "hardware",
    #     "open",
    # )

    request4 = ServiceRequest(
            "SR-1001",
             "",
             "hardware",
             "open",
         )
    print(request4.summary())
    print()
    # Invalid status
    # request1.status = "waiting"


    # --------------------------------------------------
    # OPTIONAL CHALLENGE 1 — CATEGORY VALIDATION
    # Complete only after the core TODOs are working.
    #
    # Go back to __init__() and change category handling so:
    #   - allowed values are hardware, software, access
    #   - category is converted to lowercase
    #   - an invalid category raises ValueError
    #
    # Suggested error message:
    #   "Category must be hardware, software, or access."
    # --------------------------------------------------

    # After completing Challenge 1, uncomment to test:
    #
    # ServiceRequest(
    #     "SR-1002",
    #     "Need software",
    #     "other",
    #     "open",
    # )


    # --------------------------------------------------
    # OPTIONAL CHALLENGE 2 — close()
    # Complete only after the core TODOs are working.
    # --------------------------------------------------

    # request1.close()
    # print(request1.summary())


if __name__ == "__main__":
    main()
