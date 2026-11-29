# Student-Expense-Tracker
# Student Expense Tracker 💰

## About the Project

Student Expense Tracker is a Python-based command-line application designed to help students manage their daily expenses and monthly budgets. It allows users to record expenses, calculate total spending, monitor their budget, and analyse spending patterns through category-wise summaries.

## Features

The application provides seven menu options:

1. Add Expense – Add a new expense by entering its amount, category, and description.
2. View Expenses – Display all recorded expenses.
3. Calculate Total – Calculate the total amount spent.
4. Budget Check – Check remaining budget, identify overspending, and receive a warning when more than 90% of the budget is used.
5. Expense Summary – View category-wise spending, percentage distribution, highest-spending category, and biggest individual expense.
6. Change Budget – Update the monthly budget.
7. Exit – Save the data and close the application.

## Expense Categories

The application includes five expense categories:

- Food
- Travel
- Study Materials
- Subscriptions
- Other

## Technologies Used

- Python 3
- Functions
- Conditional Statements
- Loops
- Lists and Dictionaries
- JSON File Handling
- Built-in Python Modules: `json` and `os`

## Project Structure

```text
Student-Expense-Tracker/
│
├── expense_tracker.py
├── expenses.json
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

## Data Storage

The application uses a JSON file named `expenses.json` to store monthly budget information and expense records.

- Previously saved data is loaded when the application starts.
- New expenses are saved automatically.
- Updated budgets are saved.
- Data is saved again before exiting.

## Input Validation

The application includes input validation to handle:

- Invalid numerical inputs.
- Zero or negative expense amounts.
- Invalid category selections.
- Invalid menu choices.
- Missing or unreadable saved data files.

## Team Members

| Name | Student ID | GitHub Username |
|---|---|---|
| Varun Goel | S26CSEU1995 | Varungoel12-collab |
| Nav Dixit | S26CSEU2031 | navdixit10 |
| Ashish Kasana | S26CSEU2056 | ashishkasana9971 |

## Course Information

- Course: Computational Thinking and Programming
- Course Code: 2026CSAE100
- Faculty: Dr. Hardeo Kumar Thakur
- Lecture Group: G26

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

---

**Developed as a team mini-project using Python.**
