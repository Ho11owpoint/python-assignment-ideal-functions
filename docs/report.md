# Written Assignment Report

**Name:** Egemen Birol  
**Matriculation Number:** 10254279  
**Course:** CSEMDSPWP01 – Programming with Python


## 1. Introduction

This project was developed as part of the course CSEMDSPWP01 – Programming with Python. The purpose of the assignment is to process and analyze given datasets by applying object-oriented programming principles, database integration, exception handling, visualization, and unit testing in Python.

The main task of the project is to identify, for each of the four training functions, the best matching function out of fifty ideal functions by using the least squares method. After selecting the most suitable ideal functions, the next step is to map the given test data points to these functions under a defined maximum deviation rule. In addition, the results are stored in a SQLite database and visualized with Bokeh in order to make the solution transparent and reproducible.

From a software engineering perspective, the project is designed in a modular way. Separate classes are used for loading the data, matching the functions, storing the results, and creating the visualization. This structure improves readability, maintainability, and testability. Furthermore, inheritance is used to demonstrate object-oriented design, while custom exception handling ensures that data-related errors are managed properly.

Overall, the assignment combines mathematical function matching with practical Python development techniques. It demonstrates how data analysis, structured programming, automated testing, and database management can be integrated into one coherent software solution.

## 2. Class Design and Project Structure

The project was implemented using a modular and object-oriented structure. Each major responsibility was assigned to a dedicated class in order to keep the code organized and maintainable.

The `BaseLoader` class provides the shared functionality for loading CSV files. It contains the common logic for checking whether a file exists, whether it can be read correctly, and whether it is empty. The `DataLoader` class inherits from `BaseLoader` and provides specific methods for loading the training, ideal, and test datasets. This inheritance relationship avoids code duplication and demonstrates reusability.

The `FunctionMatcher` class contains the core mathematical logic of the assignment. It is responsible for calculating the sum of squared errors (SSE), finding the best matching ideal functions for the training data, calculating the maximum deviation between matched training and ideal functions, and mapping the test data to the selected ideal functions according to the required tolerance rule.

The `DatabaseManager` class manages the SQLite database output. It is used to store the imported datasets as well as the calculated matching results and mapped test data in separate tables. This makes the results persistent and easy to inspect later.

Finally, the `Plotter` class is used to generate a Bokeh visualization. It plots the selected ideal functions together with the mapped test points and saves the result as an HTML file. This supports interpretation of the computed results and fulfills the visualization requirement of the assignment.

By dividing the solution into these classes, the project follows the principle of separation of concerns. Each class has a clearly defined purpose, which simplifies development, testing, and future extension.

## 3. Use of Inheritance

Inheritance was implemented through the relationship between the `BaseLoader` and `DataLoader` classes. The `BaseLoader` class contains the generic `_load_csv_file()` method, which is responsible for reading CSV files and validating them. The `DataLoader` class extends this functionality by using inherited behavior for specific datasets such as training data, ideal data, and test data.

This design was chosen to avoid repeating the same file validation and loading logic multiple times. Without inheritance, the code for checking whether a file exists, reading it with pandas, and validating that it is not empty would have to be duplicated in several places. By placing this shared functionality in a parent class, the child class can remain concise and focused on its specific role.

The use of inheritance in this project is therefore both practical and conceptually justified. It improves code reuse, supports maintainability, and demonstrates one of the core principles of object-oriented programming as required by the assignment.

## 4. Exception Handling

Exception handling was implemented in order to make the program more robust and reliable when working with external data files. Since the project depends on CSV input files, it is important to handle possible error situations such as missing files, unreadable files, or empty datasets.

For this purpose, a custom exception class named `DataFileError` was created. This exception is raised whenever a file cannot be found, cannot be read correctly, or contains no data. Instead of allowing the program to fail with a generic Python error, the custom exception provides a more meaningful and domain-specific error message.

The exception handling logic is mainly used in the loading process. The `BaseLoader` class checks whether a file exists and whether it can be read with pandas. If one of these steps fails, a `DataFileError` is raised. In the `main.py` file, these exceptions are caught and printed in a controlled way. This improves the usability of the program and ensures that data-related problems can be identified more easily.

Using a custom exception also makes the code more structured from a software engineering perspective. It separates expected data input problems from other technical issues and supports clean and understandable error management.

## 5. Testing Strategy

Unit testing was implemented with `pytest` in order to verify the correctness of the most important parts of the program. Automated tests improve reliability and help ensure that future changes do not break existing functionality.

Several components of the project were tested. First, the `DataLoader` class was tested to verify that valid CSV files are loaded correctly into pandas DataFrames. In addition, a test was included to ensure that a missing file raises the custom `DataFileError` exception. Another test verified that `DataLoader` correctly inherits from `BaseLoader`.

The `FunctionMatcher` class was tested extensively, since it contains the core logic of the assignment. Unit tests were created for the SSE calculation, the identification of the best matching ideal functions, the calculation of maximum deviation, and the mapping of test data to ideal functions. These tests ensure that the mathematical and logical operations of the matching process behave as expected.

The `DatabaseManager` class was tested by checking whether saving a DataFrame creates a valid SQLite database file. The `Plotter` class was tested by verifying that the Bokeh visualization is successfully written to an HTML output file.

Overall, the testing strategy focused on validating the most important functional components of the project. This provides confidence that the solution is correct, reproducible, and maintainable.

## 6. Results and Conclusion

The implemented program successfully identified the four best matching ideal functions for the four training functions by using the least squares method. The resulting matches were:

- `y1 -> y13`
- `y2 -> y24`
- `y3 -> y36`
- `y4 -> y40`

For each of these matches, the maximum deviation between the training function and the selected ideal function was calculated. These deviations were then used together with the factor `sqrt(2)` to determine whether a given test data point could be assigned to one of the selected ideal functions.

As a result, 34 test data points could be mapped successfully. The mapped data, together with the original datasets and the best match information, were stored in a SQLite database. In addition, a Bokeh HTML plot was generated in order to visualize the selected ideal functions and the mapped test points.

In conclusion, the project fulfills the major technical requirements of the assignment. It combines mathematical matching, database storage, visualization, exception handling, inheritance, and automated testing in a single Python application. The modular class-based design also makes the solution easy to understand and extend. Therefore, the implemented system can be considered both functionally correct and well-structured from a software engineering perspective.

## 7. Additional Task: Git Commands

The following Git commands can be used to clone, update, and submit changes to the `develop` branch of a remote repository.

### Clone the repository and switch to the develop branch

```bash
git clone -b develop <repository-url>
cd <repository-folder>
git checkout develop
git pull origin develop