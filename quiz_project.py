# Quiz data: one list of questions, one list of option tuples, and one list of correct answers.
questions = [
    "What is the capital of France?",
    "What is 2 + 2?",
    "Who is Virat Kohli?",
    "What is the boiling point of water in Celsius?",
    "What is the largest planet in our solar system?",
]

options = [
    ("A. Berlin", "B. Tokyo", "C. Paris", "D. Delhi"),
    ("A. 3", "B. 4", "C. 5", "D. 6"),
    ("A. A cricketer", "B. A singer", "C. A politician", "D. A scientist"),
    ("A. 90°C", "B. 100°C", "C. 110°C", "D. 120°C"),
    ("A. Earth", "B. Jupiter", "C. Saturn", "D. Mars"),
]

# Correct answer keys for each question.
answers = ["C", "B", "A", "B", "B"]

# Index and score tracking.
question_num = 0
score = 0

# Loop through every question in the quiz.
for question in questions:
    print("------------------------------------------------------------")
    print(question)

    # Show the answer options associated with this question.
    for option in options[question_num]:
        print(option)

    # Get the user's answer and normalize it to uppercase for comparison.
    user_answer = input("Enter your answer (A, B, C, or D): ")

    # Check whether the answer is correct and update score accordingly.
    if user_answer.upper() == answers[question_num]:
        print("Correct!")
        score += 1
    else:
        print("Incorrect. The correct answer is:", answers[question_num])
        score -= 1

    # Move to the next question index.
    question_num += 1

# Calculate the final score as a percentage of total questions.
final_score = score / len(questions) * 100
print("-----------------------------")
print("Quiz completed!")
print(f"Your final score is: {final_score}%")

# Provide feedback based on performance.
if final_score >= 80:
    print("Excellent performance! Keep it up.")
elif final_score >= 50:
    print("Average performance! You can do better.")
else:
    print("Poor performance! Better luck next time.")
