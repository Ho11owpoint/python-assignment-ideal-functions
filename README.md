# Python Assignment – Ideal Functions

**Name:** Egemen Birol  
**Matriculation Number:** 10254279

## Project Description
This project was developed for the IU course **CSEMDSPWP01 – Programming with Python**.

The goal of the project is to:
- load training, ideal, and test data from CSV files,
- determine the best matching ideal functions for the training functions using the least squares method,
- map test data points to the selected ideal functions based on the maximum allowed deviation,
- store all relevant results in a SQLite database,
- visualize the results using Bokeh,
- and validate the implementation with unit tests.

## Project Structure

python_assignment/
│
├── data/
│   ├── ideal.csv
│   ├── test.csv
│   └── train.csv
├── docs/
├── output/
│   ├── assignment.db
│   └── ideal_functions_plot.html
├── src/
│   ├── base_loader.py
│   ├── data_loader.py
│   ├── database.py
│   ├── exceptions.py
│   ├── main.py
│   ├── matcher.py
│   └── plotter.py
├── tests/
│   ├── test_data_loader.py
│   ├── test_database.py
│   ├── test_matcher.py
│   └── test_plotter.py
├── .gitignore
├── README.md
└── requirements.txt

Technologies Used

Python

pandas

SQLAlchemy

SQLite

Bokeh

pytest

Object-Oriented Design

The project uses object-oriented programming principles:

BaseLoader is the parent class for shared CSV loading logic.

DataLoader inherits from BaseLoader.

FunctionMatcher handles SSE calculation, best function matching, deviation calculation, and test data mapping.

DatabaseManager stores results in SQLite.

Plotter creates the visualization output.

Exception Handling

Custom exception handling is implemented through the DataFileError class to handle missing, unreadable, or empty data files.

Testing

Unit tests were implemented using pytest for:

data loading,

inheritance,

SSE calculation,

best match selection,

deviation calculation,

test data mapping,

database writing,

and plot generation.

Output;

The project generates:

a SQLite database file: output/assignment.db

a Bokeh HTML plot: output/ideal_functions_plot.html

How to Run

Activate the virtual environment and run:

python src/main.py

To execute the tests:

pytest -v