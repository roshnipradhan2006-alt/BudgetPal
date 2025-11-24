# 🧾 Project Statement – BudgetPal (Mini Expense Tracker)

**Submitted by:** Roshni Pradhan  
**Course:** VITyarthi – Build Your Own Project  
**Language Used:** Python 3  
**Date:** November 2025  

---

## 1. Title of the Project
**BudgetPal – Mini Expense Tracker**

---

## 2. Problem Statement
In today’s student life, money often slips away without realizing how or where it’s spent. Many students and young professionals have no simple way to track their daily expenses or stay within their monthly budget.  

**BudgetPal** was created to solve this everyday problem.  
It’s a small, Python-based expense tracker that helps users record daily spending, set a monthly budget, and get alerts when their expenses go beyond their planned limit. It works completely offline, making it private, simple, and reliable.

---

## 3. Objectives
- To design a simple expense tracking application using Python and SQLite.  
- To let users easily add, view, edit, and delete expenses.  
- To allow setting a monthly budget limit and compare it with spending.  
- To show a clean monthly summary with category-wise totals.  
- To alert users when 80% or 100% of their budget is used.  
- To build a small real-world project applying programming and database concepts.

---

## 4. Scope of the Project
BudgetPal is made for students and beginners who want to manage their expenses better. It helps users see exactly where their money goes and encourages better financial habits.  
The project runs in a **command-line interface**, doesn’t require internet access, and uses a lightweight **SQLite database** for storing data. It’s small, easy to maintain, and perfect for demonstrating practical Python skills.

---

## 5. Hardware and Software Requirements
| Type | Description |
|------|-------------|
| **Hardware** | Any laptop or PC with at least 2 GB RAM |
| **Operating System** | Windows / macOS / Linux |
| **Software** | Python 3, SQLite3 (built-in), Visual Studio Code |
| **Storage** | Less than 10 MB |

---

## 6. System Design
**Architecture Overview:**  

- The user interacts with a simple menu-driven terminal app.  
- Python performs data operations such as Add, Edit, Delete, View, and Summary.  
- SQLite stores all expenses and budget information permanently in a local file.

**Database Tables:**
1. `expenses(id, date, cat, amt, note)`  
2. `budgets(month, limit_amt)`

---

## 7. Functional Modules
| Module | Description |
|---------|-------------|
| **Expense Management** | Add, view, edit, and delete expense entries |
| **Budget Management** | Set and track a monthly budget limit |
| **Summary & Alerts** | Show total, category-wise spending, and alert when crossing 80% or 100% of the budget |

---

## 8. Non-Functional Requirements
| Property | Description |
|-----------|-------------|
| **Usability** | Clean text-based menu, simple to navigate |
| **Reliability** | Data safely stored in SQLite |
| **Performance** | Fast operations even with many records |
| **Maintainability** | Modular code that’s easy to update |
| **Portability** | Works on any system with Python 3 installed |

---

## 9. Implementation Details
The project is developed in **Python 3** using the built-in **sqlite3** library for database operations.  
All actions like adding, viewing, editing, and deleting are handled through small, modular functions.  
Each record is stored permanently in `budgetpal.db`, so data is not lost after closing the program.  
The interface is menu-driven, lightweight, and simple enough for anyone to use.

---

## 10. Expected Output / Results
- Displays a neat, menu-based interface for expense tracking.  
- Allows adding, viewing, and editing records easily.  
- Generates category-wise monthly summaries.  
- Shows warning messages when spending crosses 80% or 100% of the set budget.  
- Keeps all data safe in the local database.

Example Menu:

========================
      💰 BudgetPal
------------------------
1) Add Expense
2) View Expenses
3) Edit Expense
4) Delete Expense
5) Set Monthly Budget
6) Monthly Summary
0) Exit
========================

---

## 11. Future Enhancements
- Add income and savings goal tracking.  
- Export data to Excel or CSV format.  
- Add graphs or charts for visualization.  
- Create a GUI version using Tkinter.

---

## 12. Conclusion
**BudgetPal** is a small but meaningful project that teaches how Python can solve real-life problems.  
It shows how a few lines of code and a simple database can make daily money management easier and smarter.  
The project perfectly fulfills the goal of the **Vidyarthi “Build Your Own Project”** initiative — combining coding, creativity, and usefulness in one practical tool.
