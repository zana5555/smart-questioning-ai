# Smart Questioning – Python Guessing Game

## Project Overview

Smart Questioning is a Python command-line game that attempts to guess an animal or object by asking the user a series of questions.

The project was developed to practise Python programming, algorithm design, logical thinking, and debugging.

## How It Works

1. The user thinks of an animal or object.
2. The program loads the relevant data from an Excel knowledge base.
3. It asks questions about the item's characteristics.
4. Based on the user's answers, it eliminates incompatible candidates.
5. The process continues until one candidate remains or no further useful questions are available.
6. If one candidate remains, the program presents its guess and asks for confirmation.

The program supports yes/no questions and multiple-choice questions for numerical or text-based characteristics.

## Algorithm Flowchart

![Python Object Guessing Flowchart](Python%20Object%20Guessing%20Flowchart.png)

## Technologies Used

- Python
- pandas
- Microsoft Excel
- Visual Studio Code
- Git and GitHub

## Project Files

- **game.py** — Main Python game
- **SmartQuestioning_KnowledgeBase.xlsx** — Excel database containing animals, objects, and their characteristics
- **Python Object Guessing Flowchart.png** — Visual representation of the algorithm

## How to Run

Install the required Python libraries:

`python -m pip install pandas openpyxl`

Run the program:

`python game.py`

Keep the Excel file in the same folder as the Python script.

## Current Limitations

This is an educational, rule-based project. It does not currently use machine learning or automatically learn from previous games.

Questions are selected in the order of the Excel columns, rather than through an optimized question-selection algorithm.

Future improvements could include more efficient question selection, learning from user feedback, and a graphical interface.

## Learning Objectives

This project demonstrates practical experience with Python loops, conditions, user input, pandas DataFrames, Excel data processing, candidate filtering, algorithm planning, and debugging.
