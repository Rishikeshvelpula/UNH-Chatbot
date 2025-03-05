"""
File: test_rag.py
Author: Venkat Sai Vainala
Contributors: Deepthi Velicherla
Date: 11-30-2024

"""

import os
import requests
import json
from deepeval.metrics import AnswerRelevancyMetric, FaithfulnessMetric
from deepeval.test_case import LLMTestCase

# Set the OpenAI API key as an environment variable

apikey = os.getenv("OPENAI_API_KEY")

# Predefined test cases for evaluating the chatbot
# Each test case includes a question, expected answer, and relevant retrieval context
test_cases = [
    {
        "question": "What are the two options for completing the M.S in Information Technology?",
        "expected_answer": "The program has two options: the Professional Option (33 credits) and the Thesis Option (30 credits).",
        "retrieval_context": [
            "The M.S. in Information Technology program has two options for completion:",
            "Professional Option: 27 credits coursework and 6 credits of Culminating Experience with Master’s Project and/or Internship (total of 33 credits).",
            "Thesis Option: 24 credits coursework and 6 credits of Culminating Experience with Master's Thesis (total of 30 credits)."
        ]
    },
    {
        "question": "How many credits are needed for the Thesis Option?",
        "expected_answer": "You need 30 credits: 24 from coursework and 6 from a master's thesis.",
        "retrieval_context": [
            "Thesis Option: 24 credits coursework and 6 credits of Culminating Experience with Master's Thesis (total of 30 credits)."
        ]
    },
    {
        "question": "What is the difference between the Professional Option and the Thesis Option?",
        "expected_answer": "The Professional Option requires 33 credits, including 27 credits of coursework and 6 credits of a culminating experience (project or internship). The Thesis Option requires 30 credits, including 24 credits of coursework and 6 credits for a master's thesis.",
        "retrieval_context": [
            "Professional Option: 27 credits coursework and 6 credits of Culminating Experience with Master’s Project and/or Internship (total of 33 credits).",
            "Thesis Option: 24 credits coursework and 6 credits of Culminating Experience with Master's Thesis (total of 30 credits)."
        ]
    },
    {
        "question": "How many credits are needed for the Professional Option?",
        "expected_answer": "You need 33 credits: 27 from coursework and 6 from a project or internship.",
        "retrieval_context": [
            "Professional Option: 27 credits coursework and 6 credits of Culminating Experience with Master’s Project and/or Internship (total of 33 credits)."
        ]
    },
    {
    "question": "What is COMP 801 about?",
    "expected_answer": "COMP 801 is about Integrated Computing Practice, and it's a required course in the program.",
    "retrieval_context": [
        "COMP 801 Integrated Computing Practice is a required core course in the program."
    ]
    },
    {
        "question": "Which course must students enroll in within their first nine credits?",
        "expected_answer": "Students are required to enroll in COMP 801 Integrated Computing Practice within their first nine credits in the program.",
        "retrieval_context": [
            "Students are required to enroll in COMP 801 within their first nine credits in the program."
        ]
    },
    {
    "question": "Which course should students take first in the program?",
    "expected_answer": "Students are required to take COMP 801 within their first nine credits.",
    "retrieval_context": [
        "Students are required to enroll in COMP 801 within their first nine credits in the program."
    ]
    },
    {
        "question": "What are the elective courses?",
        "expected_answer": "Elective courses can be in various disciplines, including computing (COMP), computer science (CS), business and administration (ADMN), analytics and data science (DATA), and more.",
        "retrieval_context": [
            "Elective courses can be in various disciplines, including computing (COMP), computer science (CS), business and administration (ADMN), analytics and data science (DATA), and more."
        ]
    },
    {
    "question": "What is the course COMP 893: Team Project Internship for graduate students?",
    "expected_answer": "It is for students who are in their last semester of study and need to fulfill the internship requirements.",
    "retrieval_context": [
        "COMP 893 Team Project Internship is one of the culminating experience courses available in the Professional Option, which requires students to complete two different courses from the list for a total of 6 credits."
    ],
    },
    {
        "question": "What are the AI and intelligent systems courses?",
        "expected_answer": "Students choose between COMP 840 (Machine Learning Applications) or COMP 841 (Practical AI).",
        "retrieval_context": [
            "Intelligent Systems:",
            "COMP 840 Machine Learning Applications and Tools - 3 credits.",
            "or",
            "COMP 841 Practical Artificial Intelligence - 3 credits."
        ]
    },
    {
        "question": "What are the software development courses?",
        "expected_answer": "Students choose between COMP 805 (Full Stack Development) or COMP 830 (Software Development).",
        "retrieval_context": [
            "Development:",
            "COMP 805 Full Stack Development - 3 credits.",
            "or",
            "COMP 830 Software Development - 3 credits."
        ]
    },
    {
        "question": "What is the Culminating Experience for the Thesis Option?",
        "expected_answer": "Students must complete a 6-credit COMP 899 Master’s Thesis.",
        "retrieval_context": [
            "Thesis Option: COMP 899 Master’s Thesis 6 credits."
    ]
    },
    {
        "question": "What is the course ID for the Thesis Option?",
        "expected_answer": "The course ID for the Thesis Option is COMP 899 (Master's Thesis).",
        "retrieval_context": [
            "Thesis Option: COMP 899 Master’s Thesis - 6 credits."
        ]
    },
    {
        "question": "What is COMP 815 about?",
        "expected_answer": "COMP 815 focuses on Information Security, teaching how to secure information systems.",
        "retrieval_context": [
            "Security:",
            "COMP 815 Information Security - 3 credits."
        ]
    },
    {
        "question": "What is COMP 885 about?",
        "expected_answer": "COMP 885 is about Applied Cryptography, covering techniques for encrypting and securing data.",
        "retrieval_context": [
            "Security:",
            "COMP 885 Applied Cryptography - 3 credits."
        ]
    },
    {
        "question": "What are the project and internship options for the Professional Option?",
        "expected_answer": "Students must complete 6 credits from COMP 891 (Internship), COMP 893 (Team Project Internship), or COMP 898 (Master’s Project).",
        "retrieval_context": [
            "Professional Option: Must complete two different courses from the following list for a total of 6 credits.",
            "COMP 891 Internship Experience - 3 credits.",
            "COMP 893 Team Project Internship - 3 credits.",
            "COMP 898 Master’s Project - 3 credits."
        ]
    },
    {
        "question": "How many elective credits do students need for the Thesis Option?",
        "expected_answer": "Students in the Thesis Option must complete 6 credits of elective coursework.",
        "retrieval_context": [
            "Elective Courses:",
            "Thesis Option - Elective Coursework - 6 credits."
        ]
    },
    {
        "question": "Which courses focus on system architecture and integration?",
        "expected_answer": "Students can choose between COMP 835 (Secure Networking Technologies) and COMP 851 (System Integration and Architecture).",
        "retrieval_context": [
            "Operations:",
            "COMP 835 Secure Networking Technologies - 3 credits.",
            "or",
            "COMP 851 System Integration and Architecture - 3 credits."
        ]
    },
    {
    "question": "Can students take electives from other disciplines?",
    "expected_answer": "Yes, electives can be from computing, computer science, business, analytics, and more.",
    "retrieval_context": [
        "Elective courses can be in various disciplines, including computing (COMP), computer science (CS), business and administration (ADMN), analytics and data science (DATA), and more."
    	]
    },
    {
    "question": "What is the focus of COMP 820?",
    "expected_answer": "COMP 820 is about Database Systems and Technologies, focusing on managing databases.",
    "retrieval_context": [
        "COMP 820 Database Systems and Technologies is a core course that focuses on managing databases."
    	]
    },
    {
        "question": "What is COMP 835 about?",
        "expected_answer": "COMP 835 focuses on Secure Networking Technologies, which are used to protect networks.",
        "retrieval_context": [
            "COMP 835 Secure Networking Technologies is a required core course that covers network security principles."
        ]
    },
    {
        "question": "What is COMP 851 about?",
        "expected_answer": "COMP 851 is about System Integration and Architecture, covering how systems are designed and integrated.",
        "retrieval_context": [
            "COMP 851 System Integration and Architecture is an operations-related core course covering system design and integration."
        ]
    },
    {
        "question": "What is COMP 840 about?",
        "expected_answer": "COMP 840 covers Machine Learning Applications and Tools, teaching students about AI tools.",
        "retrieval_context": [
            "COMP 840 Machine Learning Applications and Tools is an Intelligent Systems core course."
        ]
    },
    {
        "question": "What is COMP 841 about?",
        "expected_answer": "COMP 841 is about Practical Artificial Intelligence, covering real-world AI applications.",
        "retrieval_context": [
            "COMP 841 Practical Artificial Intelligence is an Intelligent Systems core course."
        ]
    },
    {
        "question": "What is the focus of COMP 805?",
        "expected_answer": "COMP 805 is about Full Stack Development, which covers building both front-end and back-end software.",
        "retrieval_context": [
            "COMP 805 Full Stack Development is a Development core course that covers both front-end and back-end development."
        ]
    },
    {
        "question": "What is COMP 830 about?",
        "expected_answer": "COMP 830 focuses on Software Development, covering techniques for building software applications.",
        "retrieval_context": [
            "COMP 830 Software Development is a Development core course that focuses on software engineering techniques."
        ]
    },
    {
        "question": "What are the available options for the Culminating Experience in the Professional Option?",
        "expected_answer": "Students must complete two different courses from COMP 891 (Internship Experience), COMP 893 (Team Project Internship), or COMP 898 (Master’s Project), totaling 6 credits.",
        "retrieval_context": [
            "Professional Option: Must complete two different courses from the following list for a total of 6 credits: COMP 891 Internship Experience, COMP 893 Team Project Internship, COMP 898 Master’s Project."
        ]
    },
    {
        "question": "What are the main course categories in the M.S. in Information Technology program?",
        "expected_answer": "The main course categories are: Data, Operations, Intelligent Systems, Development, and Security.",
        "retrieval_context": [
            "The M.S. in Information Technology program has core courses categorized into Data, Operations, Intelligent Systems, Development, and Security."
        ]
    },
    {
        "question": "What are the security-based course options?",
        "expected_answer": "Students can choose between COMP 815 (Information Security) and COMP 885 (Applied Cryptography) for security coursework.",
        "retrieval_context": [
            "Security: COMP 815 Information Security or COMP 885 Applied Cryptography."
        ]
    },
    {
        "question": "What are the network-related course options?",
        "expected_answer": "Students can choose between COMP 835 (Secure Networking Technologies) and COMP 851 (System Integration and Architecture) for network-related coursework.",
        "retrieval_context": [
            "Students can select between COMP 835 Secure Networking Technologies and COMP 851 System Integration and Architecture as part of the network-related coursework."
        ]
    },
    {
        "question": "What are the courses focused on database and data technologies?",
        "expected_answer": "Students can choose between COMP 820 (Database Systems and Technologies) and COMP 821 (Big Data for Data Engineers).",
        "retrieval_context": [
            "Students can take COMP 820 Database Systems and Technologies or COMP 821 Big Data for Data Engineers for database and data-related coursework."
        ]
    },
    {
        "question": "What are the possible courses to fulfill the 6-credit Culminating Experience in the Professional Option?",
        "expected_answer": "Students can choose from COMP 891 (Internship Experience), COMP 893 (Team Project Internship), or COMP 898 (Master’s Project).",
        "retrieval_context": [
            "Professional Option: Must complete two different courses from the following list for a total of 6 credits: COMP 891 Internship Experience, COMP 893 Team Project Internship, COMP 898 Master’s Project."
        ]
    },
    {
        "question": "Can students switch between the Professional and Thesis options?",
        "expected_answer": "The catalog does not explicitly state whether students can switch between options. It is best to consult with an academic advisor.",
        "retrieval_context": [
            "The catalog does not provide information on switching between options. Students should consult an academic advisor for guidance."
        ]
    },
    {
        "question": "Which culminating experience is required for the Thesis Option?",
        "expected_answer": "Students in the Thesis Option must complete COMP 899 (Master’s Thesis) for 6 credits.",
        "retrieval_context": [
            "Thesis Option: COMP 899 Master’s Thesis 6 credits."
        ]
    },
    {
        "question": "Which courses focus on system architecture and integration?",
        "expected_answer": "Students can choose between COMP 835 (Secure Networking Technologies) and COMP 851 (System Integration and Architecture).",
        "retrieval_context": [
            "Students can take COMP 835 Secure Networking Technologies or COMP 851 System Integration and Architecture for system architecture and integration coursework."
        ]
    },
    {
        "question": "How many elective credits do students need for the Thesis Option?",
        "expected_answer": "Students in the Thesis Option must complete 6 credits of elective coursework.",
        "retrieval_context": [
            "Thesis Option - Elective Coursework: 6 credits."
        ]
    },
    {
        "question": "What is the total number of core courses a student must take in the program?",
        "expected_answer": "Students must take five core courses, each covering different domains like data, operations, intelligent systems, development, and security.",
        "retrieval_context": [
            "The M.S. in Information Technology program has core courses categorized into Data, Operations, Intelligent Systems, Development, and Security."
        ]
    },
    {
        "question": "Can students in the Thesis Option take an internship for credit?",
        "expected_answer": "No, students in the Thesis Option must complete a master's thesis (COMP 899) instead of an internship.",
        "retrieval_context": [
            "Thesis Option: COMP 899 Master’s Thesis 6 credits. There is no mention of an internship option in the Thesis track."
        ]
    },
    {
        "question": "What types of projects are included in COMP 898 Master’s Project?",
        "expected_answer": "COMP 898 involves real-world IT projects that integrate knowledge from coursework and can be completed individually or as part of a team.",
        "retrieval_context": [
            "COMP 898 Master’s Project is part of the Culminating Experience in the Professional Option and involves real-world IT projects."
        ]
    },
    {
        "question": "What are the two options for completing the orientation program?",
        "expected_answer": "The orientation program offers two options: the In-Person Option and the Online Option.",
        "retrieval_context": [
        "The orientation program provides two options for completion: an In-Person Option and an Online Option, depending on your preference and availability."
    ]
    },
    {
        "question": "What should I bring for the In-Person Orientation?",
        "expected_answer": "For the In-Person Orientation, bring a government-issued ID, your student ID (if available), and any necessary documents for registration or health forms.",
        "retrieval_context": [
        "For the In-Person Orientation, bring your government-issued ID, student ID (if available), and any other required documents like registration paperwork or health forms."
    ]
    },
    {
        "question": "How can I register for the Online Orientation?",
        "expected_answer": "To register for the Online Orientation, visit the orientation registration portal on the university website and follow the instructions provided.",
        "retrieval_context": [
        "To register for the Online Orientation, visit the registration portal on the university website and complete the required steps."
    ]
    },
    {
        "question": "When does the International Graduate Orientation begin?",
        "expected_answer": "The orientation begins on Monday, August 18, 2025.",
        "retrieval_context": [
        "The orientation begins on Monday, August 18, 2025."
    ]
    },
    {
        "question": "Is in-person attendance required for orientation?",
        "expected_answer": "Yes, in-person attendance is mandatory.",
        "retrieval_context": [
        "Yes, in-person attendance is mandatory for the orientation program."
    ]
    },
    {
        "question": "What is the duration of the International Graduate Orientation?",
        "expected_answer": "It runs from August 18, 2025, to August 22, 2025.",
        "retrieval_context": [
      "The orientation runs from August 18, 2025, to August 22, 2025."
    ]
    },
    {
        "question": "What should students bring on the first day of orientation?",
        "expected_answer": "A laptop computer is required, while cell phones and tablets can be used in some cases.",
        "retrieval_context": [
        "Students are required to bring a laptop computer on the first day. Cell phones and tablets can be used in some cases."
    ]
    }
]
    

# Function to send a question to the chatbot and retrieve its response
def get_chatbot_response(question):
    """
    Sends a question to the chatbot and retrieves the response.
    Args:
        question (str): The question to ask the chatbot.
    Returns:
        str: The chatbot's response or None if an error occurs.
    """
    response = requests.post('http://127.0.0.1:80/ask', json={"message": question})
    if response.status_code == 200:
        return response.json().get("response", "")
    return None

# Function to evaluate a single test case
def evaluate_test_case(test_case):
    """
    Evaluates a chatbot response against a test case using relevancy and faithfulness metrics.
    Args:
        test_case (dict): A dictionary containing the question, expected answer, and retrieval context.
    Returns:
        dict: Evaluation results including relevancy and faithfulness scores.
    """
    actual_output = get_chatbot_response(test_case["question"])
    if not actual_output:
        print(f"Error fetching chatbot response for question: {test_case['question']}")
        return None

    # Create a test case object for evaluation
    llm_test_case = LLMTestCase(
        input=test_case["question"],
        actual_output=actual_output,
        expected_output=test_case["expected_answer"],
        retrieval_context=test_case["retrieval_context"]
    )

    # Evaluate relevancy and faithfulness of the chatbot response
    relevancy_metric = AnswerRelevancyMetric(threshold=0.9, model="gpt-4")
    faithfulness_metric = FaithfulnessMetric(threshold=0.9, model="gpt-4")

    relevancy_metric.measure(llm_test_case)
    faithfulness_metric.measure(llm_test_case)

    # Compile results
    result = {
        "question": test_case["question"],
        "actual_answer": actual_output,
        "expected_answer": test_case["expected_answer"],
        "relevancy_score": relevancy_metric.score,
        "faithfulness_score": faithfulness_metric.score,
        "relevancy_reason": relevancy_metric.reason,
        "faithfulness_reason": faithfulness_metric.reason,
        "retrieval_context": test_case["retrieval_context"]
    }

    # Update the test case with the actual chatbot output
    test_case["actual_answer"] = actual_output
    test_case["relevancy_reason"] = relevancy_metric.reason
    test_case["faithfulness_reason"] = faithfulness_metric.reason
    return result

# Function to evaluate all test cases and save results
def run_tests():
    """
    Runs all test cases, evaluates chatbot performance, and saves results to JSON files.
    """
    results = []
    updated_test_cases = []

    # Evaluate each test case
    for test_case in test_cases:
        result = evaluate_test_case(test_case)
        if result:
            results.append(result)
            updated_test_cases.append(test_case)

    # Save evaluation results to a JSON file
    with open("evaluation_results.json", "w") as results_file:
        json.dump(results, results_file, indent=4)

    # Save updated test cases (with actual outputs) to another JSON file
    with open("updated_test_cases.json", "w") as test_cases_file:
        json.dump(updated_test_cases, test_cases_file, indent=4)

    print("\nEvaluation completed. Results saved to 'evaluation_results.json'.")
    print("Updated test cases saved to 'updated_test_cases.json'.")

# Entry point for the script
if __name__ == "__main__":
    run_tests()