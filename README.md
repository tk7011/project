# Airport Management System
#### Video Demo: https://www.youtube.com/watch?v=ZfK5mzYZbng

## Overview
The **Airport Management System** project helps in tracking planes arriving and departing from an airport. Users can **add aircraft, record their arrivals, and mark their status when they depart** with the assistance of the system. The project offers a basic and user-friendly terminal-based interface while maintaining proper record-keeping through a CSV file.

## Features
- **Add Planes**: Users are able to add a serial number and airline for a plane to indicate its arrival.
- **Edit Plane Status**: Users can modify the status of a plane to "Departure" after it has arrived.
- **Search Functionality**: Users can search for a specific plane using its serial number to view its status.
- **User-Friendly Interface**: The system employs **ASCII art (using pyfiglet)** and **tabulated data (using tabulate)** for convenience.

## Project Files
- **`main.py`** – The core of the program, which handles all operations like adding/modifying planes and searching records.
- **`test_project.py`** – A set of tests with `pytest` to verify the program behaves as desired.
- **`requirements.txt`** – Lists that need to be installed before running the program.
- **`table.csv`** – The database with plane records, including plane number, airline, status (Arrival/Departure), and timestamp.
- **`README.md`** – Overview file of the project.

## Design Decisions
1. **CSV Storage**: Utilized CSV for simplicity and portability.
2. **Regex Validation**: Validates plane numbers in the form (e.g., A123) and airline names as consisting of letters only.
3. **Terminal-Based UI**: Keeps the program simple and prevents the GUI overhead.

## Future Enhancements
- Integration of live updates through an API for live tracking.

This project was a great learning experience in Python where I tried to implement what we learned from CS50p lectures. Hope you like it!