# Student-Expense-Tracker
# Student Expense Tracker 💰

## About the Project

Student Expense Tracker is a Python-based command-line application designed to help students manage their daily expenses and monthly budgets. It allows users to record expenses, calculate total spending, monitor their budget, and analyse spending patterns through category-wise summaries.

## Features

The application provides seven menu options:

- Add Expense: Add a new expense by entering its amount, category, and description.
- View Expenses: Display all recorded expenses in a numbered table.
- Calculate Total: Calculate the total amount spent.
- Budget Check: Check remaining budget, identify overspending, and receive a warning when 80% or more of the budget is used.
- Expense Summary: View category-wise spending, percentage distribution, highest-spending category, and biggest individual expense.
- Change Budget: Update the monthly budget.
- Exit: Save the data and close the application.

## Expense Categories

1. Food
2. Travel
3. Study Materials
4. Subscriptions
5. Other

## Technologies Used

- Python 3
- Functions and classes (`Expense`, `ExpenseTracker`)
- Conditional Statements
- Loops
- Lists and Dictionaries
- JSON File Handling
- Built-in Python Modules: `json`, `os`, `datetime`, and `unittest` (for tests)

## Project Structure

```
Student-Expense-Tracker/
│
├── expense_tracker.py         # Main program
├── test_expense_tracker.py    # Unit tests
├── expenses.json              # Created automatically after first use
└── README.md
```

## How to Run the Project

Step 1: Install Python 3 on your computer.

Step 2: Clone or download this repository.

Step 3: Open the project folder in Terminal or Command Prompt.

Step 4: Run the following command:

```bash
python expense_tracker.py
```

If your computer uses Python 3 separately, run:

```bash
python3 expense_tracker.py
```

**Step 5:** Enter your monthly budget and select an option from the menu.

## How to Run the Tests

```bash
python3 test_expense_tracker.py
```

All 9 tests should pass.

## Data Storage

The application uses a JSON file named `expenses.json` to store the monthly budget and expense records.

- Previously saved data is loaded when the application starts.
- New expenses are saved automatically.
- Updated budgets are saved.
- Data is saved again before exiting.

Each expense stores its amount, category, description, and date.

## Input Validation

The application includes input validation to handle:

- Invalid numerical inputs.
- Empty input.
- Zero or negative expense amounts.
- Invalid category selections.
- Invalid menu choices.
- Missing or damaged saved data files.

## Learning Outcomes

Through this project, we learned:

- Python programming fundamentals.
- Using functions, loops, and conditional statements.
- Working with lists and dictionaries.
- Taking and validating user input.
- Performing mathematical calculations.
- Managing monthly budgets and expenses.
- Reading and writing JSON files.
- Developing problem-solving and teamwork skills.

## Future Scope

Future improvements may include:

- A graphical user interface.
- Monthly and yearly expense reports.
- Graphs and charts for expense analysis.
- Exporting expense records to CSV.
- Additional expense categories.

## Team Members

| Name | Student ID | GitHub Username | Role |
|------|------------|-----------------|------|
| Nav Dixit | S26CSEU2031 | navdixit10 | Team Leader |
| Varun Goel | S26CSEU1995 | Varungoel12-collab | Member |
| Ashish Kasana | S26CSEU2056 | ashishkasana9971 | Member |

Team name: Digital Minds

## Course Information

- **Course: Computational Thinking and Programming
- Course Code: 2026CSAE100
- Faculty: Dr. Hardeo Kumar Thakur
- Lecture Group: G26

Developed as a team mini-project using Python.
