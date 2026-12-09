"""Week 9 Lab - Persisting Maintenance Requests with JSON.

HIGH-LEVEL OBJECTIVE

How do we make MaintenanceRequest objects survive after the program ends?

This lab applies the same pattern as the Product demo:

    DEMO                        LAB
    Product                     MaintenanceRequest
    ProductRepository           MaintenanceRequestRepository
    products.json               maintenance_requests.json

Big picture:

    MaintenanceRequest
            ↓
        dictionary
            ↓
          JSON
            ↓
   maintenance_requests.json

When loading, the process runs in reverse.

Complete the TODOs below, then run:

    python lab_starter.py
"""

from dataclasses import dataclass, asdict
from pathlib import Path
import json


class RepositoryError(Exception):
    """Raised when the repository cannot read stored data correctly."""
    pass


@dataclass
class MaintenanceRequest:
    """Represent one maintenance request for a rental unit."""

    request_id: str
    unit_number: str
    description: str
    status: str

    def __post_init__(self):
        """Validate and clean data after the dataclass creates the object."""

        allowed_statuses = {"open", "in_progress", "closed"}

        if not self.description.strip():
            raise ValueError("Description cannot be empty.")

        if self.status not in allowed_statuses:
            raise ValueError(
                f"Status must be one of {sorted(allowed_statuses)}."
            )

        self.description = self.description.strip()

    def summary(self) -> str:
        """Return a readable one-line summary."""
        return (
            f"{self.request_id} | Unit {self.unit_number} | "
            f"{self.status} | {self.description}"
        )

    # --------------------------------------------------
    # TODO 1: OBJECT -> DICTIONARY
    # --------------------------------------------------
    # Add to_record().
    #
    # Goal:
    # Convert this MaintenanceRequest object into a plain dictionary.
    #
    # Hint:
    # Because this is a dataclass, asdict(self) can do this for you.

    def to_record(self) -> dict:
        """Convert this MaintenanceRequest object into a dictionary."""
        return asdict(self)

    # --------------------------------------------------
    # TODO 2: DICTIONARY -> OBJECT
    # --------------------------------------------------
    # Add from_record() as a @classmethod.
    #
    # Goal:
    # Rebuild a MaintenanceRequest from a dictionary.
    #
    # Requirements:
    # - use cls(...)
    # - read request_id, unit_number, description, and status
    # - if a required field is missing, raise a clear ValueError

    @classmethod
    def from_record(cls, record: dict) -> "MaintenanceRequest":
        """Create a MaintenanceRequest object from a dictionary."""
        try:
            return cls(
                request_id=record["request_id"],
                unit_number=record["unit_number"],
                description=record["description"],
                status=record["status"],
            )

        except KeyError as error:
            raise ValueError(
                f"MaintenanceRequest record is missing the field {error}."
            ) from error
# ==================================================
# TODO 3: CREATE THE REPOSITORY
# ==================================================
#
# Create class MaintenanceRequestRepository.
#
# Design rule:
# Only the repository should know about files.
# MaintenanceRequest should NOT open or save files.

class MaintenanceRequestRepository:

# --------------------------------------------------
# TODO 3A: __init__
# --------------------------------------------------
# __init__(self, file_path)
#
# Store the location as:
#
#     self.file_path = Path(file_path)

    def __init__(self, file_path):
        self.file_path = Path(file_path)

# --------------------------------------------------
# TODO 3B: save_all()
# --------------------------------------------------
# save_all(self, requests)
#
# Steps:
# 1. Convert each MaintenanceRequest to a dictionary.
# 2. Create the parent folder if needed.
# 3. Open the file in write mode ("w").
# 4. Use json.dump(..., indent=2) to save the records.

    def save_all(self, MaintenanceRequest) -> None:
        """Save all Product objects to the JSON file."""
        records = []
        for MaintenanceRequest in MaintenanceRequest:
            records.append(MaintenanceRequest.to_record())
        self.file_path.parent.mkdir(parents=True, exist_ok=True)
        with self.file_path.open("w", encoding="utf-8") as file:
            json.dump(records, file, indent=2)
# --------------------------------------------------
# TODO 3C: load_all()
# --------------------------------------------------
# load_all(self)
#
# Steps:
# 1. If the file does not exist yet, return [].
# 2. Open the file in read mode ("r").
# 3. Use json.load() to get dictionaries.
# 4. Convert each dictionary back into a MaintenanceRequest.
# 5. Return the list of objects.

    def load_all(self) -> list:
        """Load Product objects from the JSON file."""

        if not self.file_path.exists():
            return []
        with self.file_path.open("r", encoding="utf-8") as file:
            try:
                records = json.load(file)

            except json.JSONDecodeError as error:
                raise RepositoryError(
                    f"{self.file_path} is not valid JSON: {error}"
                ) from error

        MaintenanceRequests = []
        for record in records:
            MaintenanceRequests.append(MaintenanceRequest.from_record(record))
        return MaintenanceRequests

# ==================================================
# TODO 4: HANDLE BROKEN JSON
# ==================================================
#
# Update load_all() so that invalid JSON raises RepositoryError.
#
# Remember:
#
#     missing file -> return []
#     broken JSON  -> raise RepositoryError






# ==================================================
# TODO 5: QUERY STORED OBJECTS
# ==================================================
#
# Add:
#
#     find_by_status(self, status)
#
# It should return only MaintenanceRequest objects
# whose status matches the requested status.

    def find_by_status(self, status: str):
        """Return the matching Product, or None if it is not found."""

        for MaintenanceRequest in self.load_all():
            if MaintenanceRequest.status == status:
                return MaintenanceRequest

        return None
# --------------------------------------------------
# OPTIONAL CHALLENGE
# --------------------------------------------------
# Add find_by_id(self, request_id).
#
# Return:
# - the matching request, if found
# - None, if no request matches


def main():
    # STEP 1: Create normal MaintenanceRequest objects.
    requests = [
        MaintenanceRequest(
            "MR-1001",
            "101",
            "Leaking kitchen sink",
            "open",
        ),
        MaintenanceRequest(
            "MR-1002",
            "203",
            "Outlet not working",
            "in_progress",
        ),
        MaintenanceRequest(
            "MR-1003",
            "305",
            "Heating is not turning on",
            "open",
        ),
    ]

    print("Original requests:")
    for request in requests:
        print(" ", request.summary())

    # --------------------------------------------------
    # AFTER TODO 1 and TODO 2
    # Uncomment these lines to check serialization.
    # --------------------------------------------------
    #
    print("\nFirst request as a dictionary:")
    record = requests[0].to_record()
    print(record)
    
    print("\nRebuilt object:")
    rebuilt = MaintenanceRequest.from_record(record)
    print(rebuilt)

    # --------------------------------------------------
    # AFTER TODO 3
    # Uncomment these lines to save and load JSON.
    # --------------------------------------------------
    #
    repo = MaintenanceRequestRepository("data/maintenance_requests.json")
    
    print("\nJSON file location:")
    print(repo.file_path.resolve())
    
    repo.save_all(requests)
    
    print("\nLoaded from JSON:")
    loaded = repo.load_all()
    for request in loaded:
        print(" ", request.summary())

    # --------------------------------------------------
    # AFTER TODO 5
    # Uncomment these lines to query stored requests.
    # --------------------------------------------------
    
    # print("\nOpen requests:")
    # for request in repo.find_by_status("open"):
    #     print(" ", request.summary())


if __name__ == "__main__":
    main()
