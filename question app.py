# Simple AI Quiz App (Python)

questions = [
    {
        "question": "What does AI stand for?",
        "options": ["Automated Intelligence", "Artificial Intelligence", "Advanced Internet", "Algorithmic Interface"],
        "correct": 1
    },
    {
        "question": "Which of these is a subset of Artificial Intelligence?",
        "options": ["Web Development", "Machine Learning", "Cloud Computing", "Cybersecurity"],
        "correct": 1
    },
    {
        "question": "What is the name of the AI model created by OpenAI that powers ChatGPT?",
        "options": ["BERT", "GPT", "LLaMA", "Claude"],
        "correct": 1
    },
    {
        "question": "On which technology is Deep Learning mainly based?",
        "options": ["Decision Trees", "Neural Networks", "Rule-based systems", "Genetic Algorithms"],
        "correct": 1
    },
    {
        "question": "Which company developed the AI assistant called Siri?",
        "options": ["Google", "Microsoft", "Apple", "Amazon"],
        "correct": 2
    },
    {
        "question": "What does NLP stand for in AI?",
        "options": ["New Learning Process", "Natural Language Processing", "Neural Logic Programming", "Network Layer Protocol"],
        "correct": 1
    },
    {
        "question": "Which of the following is an example of Narrow AI?",
        "options": ["A robot that can do any human job", "ChatGPT", "A fully conscious AI", "An AI with human-level general intelligence"],
        "correct": 1
    },
    {
        "question": "What is the main goal of Generative AI?",
        "options": ["Only classify data", "Generate new content (text, images, etc.)", "Only store data", "Only optimize hardware"],
        "correct": 1
    }
{
        "question": "What is the use of AI?",
        "options": ["moderization", "Only store data", "Only optimize hardware", "simplification"],
        "correct": 1
    }
]

def clear_screen():
    print("\n" * 2)

def show_question(q_num, question):
    print(f"\nQuestion {q_num}/{len(questions)}")
    print("-" * 50)
    print(question["question"])
    print()
    for i, option in enumerate(question["options"]):
        print(f"  {i + 1}. {option}")
    print()

def get_answer():
    while True:
        try:
            choice = int(input("Your answer (1-4): "))
            if 1 <= choice <= 4:
                return choice - 1  # convert to 0-based index
            else:
                print("Please enter a number between 1 and 4.")
        except ValueError:
            print("Please enter a valid number.")

def run_quiz():
    score = 0
    clear_screen()
    print("=" * 50)
    print("          SIMPLE AI QUIZ")
    print("=" * 50)
    print("Test your knowledge about Artificial Intelligence!\n")
    input("Press Enter to start...")

    for i, q in enumerate(questions, 1):
        show_question(i, q)
        user_answer = get_answer()

        if user_answer == q["correct"]:
            print("\n✓ Correct!")
            score += 1
        else:
            correct_text = q["options"][q["correct"]]
            print(f"\n✗ Wrong! The correct answer is: {correct_text}")

        input("\nPress Enter to continue...")

    # Final Results
    clear_screen()
    print("=" * 50)
    print("               QUIZ RESULTS")
    print("=" * 50)
    print(f"\nYou scored: {score} / {len(questions)}")

    percentage = (score / len(questions)) * 100
    print(f"Percentage: {percentage:.0f}%\n")

    if percentage >= 80:
        print("Excellent! You know AI very well!")
    elif percentage >= 50:
        print("Good job! Keep learning about AI.")
    else:
        print("Keep practicing! AI is a big and exciting field.")

    print("\n" + "=" * 50)

def main():
    while True:
        run_quiz()
        again = input("\nDo you want to play again? (y/n): ").lower().strip()
        if again != "y":
            print("\nThanks for playing! Keep learning AI!")
            break

if __name__ == "__main__":
    main()