# Game Trivia

A command-line trivia game built with Python. The application allows users to select a question category, answer randomly selected questions, view their results, and play multiple rounds.

## Features

- Two question categories: Math and Science
- Random selection of up to five questions per round
- Randomized answer options
- Input validation for category and answer selection
- Automatic score calculation
- Review of incorrect answers, including the correct answers
- Option to play multiple rounds

## Project Structure

```text
quiz_-_trivia_game/
│
├── main.py
├── utils.py
├── questions.json
├── README.md
├── LICENSE
└── .gitignore
```

## Requirements

- Python 3

No external Python packages are required.

## How to Run

1. Clone the repository:

   ```bash
   git clone https://github.com/UthmanTY/quiz_-_trivia_game.git
   ```

2. Navigate into the project directory:

   ```bash
   cd quiz_-_trivia_game
   ```

3. Start the application:

   **Windows:**
   ```powershell
   py main.py
   ```

   **Linux/macOS:**
   ```bash
   python3 main.py
   ```

## How to Play

1. Start the application.
2. Select a category by entering its corresponding number.
3. Answer the displayed questions by selecting a numbered option.
4. Review your score after completing the quiz.
5. Check your incorrect answers and the corresponding correct answers.
6. Choose whether to play another round or exit.

Each round contains up to five randomly selected questions.

## Project Files

| File | Description |
|---|---|
| `main.py` | Handles application startup, game flow, and replay functionality. |
| `utils.py` | Contains functions for category selection, quiz execution, input validation, result display, and loading questions. |
| `questions.json` | Stores the question categories, questions, answer options, and correct answers. |

## Concepts Practiced

- Python functions and modular programming
- Lists and dictionaries
- Loops and conditional statements
- User input and input validation
- Randomization using the `random` module
- Reading and parsing JSON files
- Exception handling
- Importing modules
- Separating application logic from the entry point

## Future Improvements

- Add more question categories.
- Allow users to choose the number of questions per round.
- Introduce difficulty levels.
- Track and save high scores.
