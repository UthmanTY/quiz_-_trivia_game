
import json
import random


def get_valid_choice(prompt, max_choice):
    """Get a valid numeric choice within the permitted range."""
    while True:
        try:
            choice = int(input(prompt))
        except ValueError:
            print("Invalid value! Please enter a valid number.")
            continue

        if 1 <= choice <= max_choice:
            return choice

        print(f"Invalid option! Please choose a number between 1 and {max_choice}.")


def select_category(categories):
    """Display available categories and return the selected questions."""

    for index, category in enumerate(categories, start=1):
        category_name = next(iter(category))
        print(f"[{index}] {category_name}")

    choice = get_valid_choice(
        "Enter the number of the category you want to play: ",
        len(categories)
    )

    selected_category = categories[choice - 1]

    return next(iter(selected_category.values()))


def quiz(questions):
    """Run a quiz using up to five randomly selected questions."""

    score = 0
    incorrect_answers = []

    selected_questions = random.sample(
        questions,
        k=min(5, len(questions))
    )

    for question_number, question in enumerate(selected_questions, start=1):

        print("--------------------")
        print(f"Question {question_number}")
        print("--------------------")
        print(question["question"])

        shuffled_options = random.sample(question["options"], len(question["options"]))

        for option_number, option in enumerate(shuffled_options, start=1):
            print(f"[{option_number}] {option}")

        choice = get_valid_choice(
            "Pick an option: ",
            len(shuffled_options)
        )

        selected_answer = shuffled_options[choice - 1]

        if selected_answer == question["answer"]:
            score += 1
        else:
            incorrect_answers.append({
                "question": question["question"],
                "selected_answer": selected_answer,
                "correct_answer": question["answer"]
            })

    return score, len(selected_questions), incorrect_answers


def display_result(score, total_questions, incorrect_answers):
    """Display the quiz score and review incorrect answers."""

    print("--------------------")
    print("Quiz Complete!")
    print(f"Score: {score}/{total_questions}")
    print("--------------------")

    wrong = total_questions - score

    print(f"You got {score} correct and {wrong} incorrect.")
    print()

    if incorrect_answers:
        print("Incorrect Answers:")
        print()

        for index, answer in enumerate(incorrect_answers, start=1):
            print(f"{index}. {answer['question']}")
            print(f"   Your answer: {answer['selected_answer']}")
            print(f"   Correct answer: {answer['correct_answer']}")
            print()


def load_questions(file_name):
    """Load questions from a JSON file and validate their structure."""

    try:
        with open(file_name, "r", encoding="utf-8") as file:
            questions = json.load(file)

    except FileNotFoundError:
        print("Questions file not found.")
        return []

    except json.JSONDecodeError:
        print("Invalid JSON data.")
        return []

    except OSError as error:
        print(f"Unable to read questions file: {error}")
        return []

    if not isinstance(questions, list) or not questions:
        print("Invalid data format: expected a non-empty list.")
        return []

    for category in questions:

        if not isinstance(category, dict) or len(category) != 1:
            print("Invalid category format.")
            return []

        category_name, question_list = next(iter(category.items()))

        if not isinstance(category_name, str) or not category_name.strip():
            print("Invalid category name.")
            return []

        if not isinstance(question_list, list) or not question_list:
            print(f"Invalid questions in category: {category_name}.")
            return []

        for question in question_list:

            if not isinstance(question, dict):
                print("Invalid question format.")
                return []

            required_fields = ("question", "options", "answer")

            if not all(field in question for field in required_fields):
                print("A question is missing required fields.")
                return []

            question_text = question["question"]
            options = question["options"]
            answer = question["answer"]

            if not isinstance(question_text, str) or not question_text.strip():
                print("Invalid question text.")
                return []

            if (
                not isinstance(options, list)
                or len(options) < 2
                or not all(
                    isinstance(option, str) and option.strip()
                    for option in options
                )
                or len(options) != len(set(options))
            ):
                print("Invalid answer options.")
                return []

            if not isinstance(answer, str) or answer not in options:
                print("The correct answer must be one of the available options.")
                return []

    return questions
