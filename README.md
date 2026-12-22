# 💸 Expense Tracker

> A simple command-line expense tracker built with Python. Add your spending, see the total, and your data stays saved even after you close the program.

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python&logoColor=white)
![Type](https://img.shields.io/badge/type-CLI-orange)
![Status](https://img.shields.io/badge/status-learning%20in%20public-brightgreen)

## 👋 About

This is my second Python project, built to practice everything I learned
so far: functions, loops, error handling, and file saving.
I wrote it by myself, broke it a few times, and fixed it.

## ✨ Features

| Feature | What it does |
|---|---|
| ➕ Add expense | Save an amount with a category (like Food or Travel) |
| 📋 Show expenses | See all your saved expenses |
| 🧮 Total | See how much you have spent in total |
| 💾 Auto-save | Data is stored in a file, so it is still there next time |
| 🛡️ Validation | Only valid amounts (more than 0) and non-empty categories are accepted |

## 🎬 Demo

```
======== Welcome to Expense Tracker ========
1. Add expense
2. Show expenses
3. Total Expenses
4. Exit

Please select an option: 1
Please enter the expense amount: 250
Please enter the category: food
Expenses added successfully
```

## 🚀 How to run

1. Install [Python 3](https://www.python.org/downloads/)
2. Download `expense_tracker.py`
3. Open a terminal in that folder and run:

```bash
python expense_tracker.py
```

Your expenses are saved automatically in a file called `expenses.json`
(it is created the first time you add an expense).

## 🧠 What I practiced

- Functions and `return` values
- Lists of dictionaries
- Input validation with `while` loops and `try/except`
- Saving and loading data with JSON
- Using a dictionary of functions as a menu

## 🛣️ Roadmap

- [ ] Category-wise total (Food: 500, Travel: 300)
- [ ] Delete an expense
- [ ] Save the date with every expense
- [ ] Simple web version one day

## 🙋 Author

Made with ☕ and a lot of debugging by **Ayush**.
