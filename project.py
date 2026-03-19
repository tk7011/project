import csv
import pyfiglet
from datetime import datetime
from tabulate import tabulate
import re

def display_library_interface():
    number = pyfiglet.figlet_format("Airport")
    print(number)

def display_bars():
    print("  [ [1] Search: ____ ]")
    print("  [ [2] Add/Edit: _______ ]")

def display_library_interface_edit():
    options = """
    +-------------------------------+
    |  1. Planes                    |
    |      [1] Add Plane            |
    |      [2] Edit Plane           |
    +-------------------------------+
    """
    print(options)

class Plane:
    def __init__(self, number, airline):
        self.number = number
        self.airline = airline

    def __str__(self):
        return f"Plane: {self.number}, Airline: {self.airline}"

    @property
    def number(self):
        return self._number

    @number.setter
    def number(self, value):
        if not re.fullmatch(r"^[A-Z]{1}\d{3}$", value):
            raise ValueError("Plane number must be 1 uppercase letter followed by 3 digits (e.g., A123).")
        self._number = value

    @property
    def airline(self):
        return self._airline

    @airline.setter
    def airline(self, value):
        if not re.fullmatch(r"^[A-Za-z]+$", value):
            raise ValueError("Airline should contain only letters.")
        self._airline = value

    @classmethod
    def get(cls):
        while True:
            try:
                number = input("Enter plane serial number (A123): ").strip().upper()
                airline = input("Enter airline: ").strip()
                return cls(number, airline)
            except ValueError as e:
                print(e)

    def add_plane(self, csv_file):
        with open(csv_file, "a", newline="") as file:
            fieldnames = ["plane_number", "airline", "status", "time"]
            writer = csv.DictWriter(file, fieldnames=fieldnames)
            if file.tell() == 0:
                writer.writeheader()
            time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            writer.writerow({"plane_number": self.number, "airline": self.airline, "status": "Arrival", "time": time})



    @staticmethod
    def edit_plane(csv_file, plane_number):
        rows = []
        plane_data = None

        with open(csv_file, "r", newline="") as file:
            reader = csv.DictReader(file)
            for row in reader:
                rows.append(row)
                if row["plane_number"] == plane_number and row["status"] == "Arrival":
                    plane_data = row

        if not plane_data:
            print("Plane not found with status 'Arrival'.")
            return

        new_departure_row = {
            "plane_number": plane_data["plane_number"],
            "airline": plane_data["airline"],
            "status": "Departure",
            "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }

        rows.append(new_departure_row)

        with open(csv_file, "w", newline="") as file:
            fieldnames = ["plane_number", "airline", "status", "time"]
            writer = csv.DictWriter(file, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(rows)

        print(f"Added new 'Departure' entry for plane {plane_number}.")


def ascii_art(csv_file):
    table = []
    with open(csv_file, "r") as file:
        reader = csv.DictReader(file)
        for row in reader:
            table.append(row)
    return tabulate(table, headers="keys", tablefmt="grid")

def search(csv_file, x):
    table = []
    with open(csv_file, "r") as file:
        reader = csv.DictReader(file)
        for row in reader:
            if x == row["plane_number"]:
                table.append(row)
    return tabulate(table, headers="keys", tablefmt="grid") if table else "Plane not found."

def main():
    csv_file = "table.csv"
    while True:
        display_library_interface()
        print(ascii_art(csv_file))
        display_bars()
        order = input().strip()

        if order == "2":
            display_library_interface_edit()
            order_add = input().strip()

            if order_add == "1":
                plane = Plane.get()
                plane.add_plane(csv_file)
                print(f"Added: {plane}")

            elif order_add == "2":
                plane_number = input("Enter plane number to edit (A123): ").strip().upper()
                matches = re.fullmatch(r"^[A-Z]{1}\d{3}$", plane_number)
                if matches:
                    Plane.edit_plane(csv_file, plane_number)
                else:
                    print("Invalid plane number format.")

        elif order == "1":
            plane_number = input("Enter plane number to search (A123): ").strip().upper()
            matches = re.fullmatch(r"^[A-Z]{1}\d{3}$", plane_number)
            if matches:
                print(search(csv_file, plane_number))
            else:
                print("Invalid plane number format.")

if __name__ == "__main__":
    main()