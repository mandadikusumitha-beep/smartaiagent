# mock_db.py

import csv

# In-memory database
DATABASE = []


def init_db(seed=True):
    """
    Initialize the mock database.
    """
    global DATABASE
    DATABASE = []

    if seed:
        print("✅ Mock database initialized.")


def save_results(results):
    """
    Save processed ticket results to memory and CSV.
    """
    global DATABASE

    for result in results:
        DATABASE.append(result.to_dict())

    export_csv("output.csv")


def export_csv(filename):
    """
    Export database contents to CSV.
    """

    if not DATABASE:
        print("⚠ No records available to export.")
        return

    fieldnames = DATABASE[0].keys()

    with open(filename, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()

        for row in DATABASE:
            writer.writerow(row)

    print(f"✅ Results exported to {filename}")


def get_all_results():
    """
    Return all stored records.
    """
    return DATABASE


def display_results():
    """
    Print all stored records.
    """

    if not DATABASE:
        print("No records found.")
        return

    print("\n========== DATABASE RECORDS ==========\n")

    for record in DATABASE:
        for key, value in record.items():
            print(f"{key}: {value}")

        print("-" * 50)