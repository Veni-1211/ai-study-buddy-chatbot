
# AI STUDY BUDDY CHATBOT

print("================================")
print("       AI STUDY BUDDY")
print("================================")

student_name = input("Enter your name: ").strip()

print("Welcome", student_name, "!")

# LIST: Store learning topics
topics = ["Python", "Artificial Intelligence", "Machine Learning", "Deep Learning"]

# DICTIONARY: Store topic descriptions
topic_details = {
    "python": "Python is a beginner-friendly programming language.",
    "artificial intelligence": "AI enables machines to perform tasks that require human-like intelligence.",
    "machine learning": "Machine Learning allows computers to learn from data.",
    "deep learning": "Deep Learning uses neural networks to learn complex patterns."
}

# LIST: Store completed topics
completed_topics = []

# DICTIONARY: Store chatbot questions and answers
chatbot_answers = {
    "what is python": "Python is a popular programming language.",
    "what is ai": "AI stands for Artificial Intelligence.",
    "what is machine learning": "Machine Learning is a part of AI that learns from data.",
    "what is deep learning": "Deep Learning uses neural networks."
}

while True:

    print("\n========== MAIN MENU ==========")
    print("1. View Learning Topics")
    print("2. Search a Topic")
    print("3. Ask the Chatbot")
    print("4. Mark Topic as Completed")
    print("5. View Learning Progress")
    print("6. Exit")

    choice = input("Enter your choice: ").strip()

    # VIEW TOPICS
    if choice == "1":

        print("Available Learning Topics:")

        for topic in topics:
            print("-", topic)

    # SEARCH TOPIC
    elif choice == "2":

        search_topic = input("Enter topic name: ").lower().strip()

        if search_topic in topic_details:
            print("Topic Found!")
            print(topic_details[search_topic])
        else:
            print("Topic not found.")

    # ASK CHATBOT
    elif choice == "3":

        question = input("Ask your question: ").lower().strip()

        if question in chatbot_answers:
            print("Chatbot:", chatbot_answers[question])
        else:
            print("Chatbot: Sorry, I don't know the answer yet.")

    # MARK TOPIC COMPLETED
    elif choice == "4":

        print("Available Topics:")

        for topic in topics:
            print("-", topic)

        completed = input("Enter completed topic: ").lower().strip()

        if completed in topic_details:

            if completed not in completed_topics:
                completed_topics.append(completed)
                print("Topic marked as completed!")
            else:
                print("This topic is already completed.")

        else:
            print("Invalid topic.")

    # VIEW PROGRESS
    elif choice == "5":

        total_topics = len(topics)
        completed_count = len(completed_topics)

        percentage = (completed_count / total_topics) * 100

        print("========== LEARNING PROGRESS ==========")
        print("Total Topics:", total_topics)
        print("Completed Topics:", completed_count)
        print("Remaining Topics:", total_topics - completed_count)
        print("Completion:", percentage, "%")

        print("Completed Topics:")

        if completed_count == 0:
            print("No topics completed yet.")
        else:
            for topic in completed_topics:
                print("-", topic)

    # EXIT
    elif choice == "6":

        print("Thank you for using AI Study Buddy!")
        print("Keep learning,", student_name)
        break

    else:
        print("Invalid choice. Please enter a number from 1 to 6.")
