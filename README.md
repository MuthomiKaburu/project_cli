# CLI-Based Voting System
# Overview

This project is a Command-Line Interface (CLI) Voting System developed using Python. It allows users to register voters and candidates, cast votes, manage records, and view election results through an interactive terminal-based interface.
The system demonstrates the application of core programming concepts such as control flow, data structures, file handling, and object-oriented programming in solving a real-world problem.

# Features
# CLI Interaction

The system is fully interactive and runs in the terminal. Users are prompted with a menu to select actions such as registering voters, casting votes, and viewing results.

CRUD Operations
The system implements more than eight CRUD operations as required:
# Create
Register a voter
Add a candidate

# Read
View all voters
View all candidates
View election results

# Update
Update voter details
Update candidate details

# Delete
Delete a voter
Delete a candidate

#Data Structures Used
The project makes use of core Python data structures:

# Dictionaries
Used to store:
Voters: voter_id → voter object
Candidates: candidate_id → candidate object
Lists

Used where necessary for:

Iteration over records
Displaying collections of voters or candidates
Example
voters = {
    "V1": {"name": "John", "has_voted": False}
}

candidates = {
    "C1": {"name": "Alice", "votes": 0}
}

# Object-Oriented Design
The system uses classes to represent entities:

Voter class
Candidate class

Each object holds its own data and behavior, improving structure and maintainability.

# Relationships Implemented
The system models a one-to-many relationship:

One election can have many candidates
Each candidate belongs to one election

Additionally:
Each voter is associated with exactly one vote (one-to-one constraint)

# File Handling
The system supports data persistence using JSON:
Saves voters and candidates to a file (data.json)
Loads data automatically when the program start.This ensures that data is not lost between program runs.

# Input Validation
The system includes validation to ensure:
No duplicate voter or candidate IDs
Only valid IDs are used
A voter cannot vote more than once
Invalid menu inputs are handled

# Project Structure
voting_system/
│── main.py
│── models.py
│── operations.py
│── file_handler.py
│── test_voting.py
│── data.json

# How to Run the Program
Navigate to the project directory:
    cd voting_system
Run the application:
    python main.py

or

python3 main.py
Follow the on-screen menu prompts to interact with the system.