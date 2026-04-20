# Hyderabad Restaurant Expert System

A Prolog-based expert recommendation system for restaurants in Hyderabad, featuring both a Python command-line interface and a Flask web graphical user interface.

## Features
- **Prolog Knowledge Base**: Over 30 restaurants categorized by cuisine, budget, dietary preferences, and more.
- **Expert System Rules**: Inference rules to match restaurants based on hard constraints (budget, cuisine, diet, meal) and soft constraints (distance, ambiance, spice).
- **Soft Constraint Relaxation**: If no exact match is found, the system intelligently relaxes soft constraints to find the closest matches.
- **Web UI**: A Flask-based responsive web app that queries the Prolog KB using PySWIP.
- **CLI Interface**: A native command-line interface for terminal users.

## Project Structure
- `restaurant_expert.pl` - The core Prolog knowledge base and reasoning engine.
- `lba.py` - Command-line interface built in Python that uses PySWIP.
- `restaurant_gui.py` - Flask web application to serve the graphical user interface.
- `templates/` - Contains HTML templates for the Web GUI.
- `verified_restaurants.csv` - The original factual dataset for restaurant details.
- `test_reachability.py` - Reachability tests.

## Installation
Requires Python 3.9+ and SWI-Prolog.
```bash
pip install -r requirements.txt
```

## Running the Web Version
```bash
python restaurant_gui.py
```
Open your browser to http://127.0.0.1:5000/

## Running the CLI Version
```bash
python lba.py
```

## Running the Test Cases
You can test the system using the predefined test cases inside the terminal:
```prolog
swipl restaurant_expert.pl
?- test_case(1).
?- test_case(2).
?- test_case(3).
```