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
        "Students are required to enroll in COMP 801 within their first nine credits in the program, they can refer to this link 'https://catalog.unh.edu/programs/#filter=.filter_37 '"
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
    },
    {
    "question": "Why is orientation important for new students?",
    "expected_answer": "Orientation provides essential information, resources, and opportunities to meet faculty, staff, and peers.",
    "retrieval_context": [
        "Orientation will provide you with important information, resources, and opportunities to meet faculty, staff, and fellow students."
    ]
},
{
    "question": "When should students arrive in New Hampshire?",
    "expected_answer": "Students are encouraged to arrive a few days before August 18, 2025, to adjust to the new time zone and settle in.",
    "retrieval_context": [
        "Students are encouraged to arrive in New Hampshire a few days before orientation to adjust to the time difference and to get settled into their new living space."
    ]
},
{
    "question": "What is the nearest international airport to UNH Manchester?",
    "expected_answer": "Logan International Airport (BOS) in Boston, Massachusetts.",
    "retrieval_context": [
        "Logan International Airport (BOS) in Boston, Massachusetts."
    ]
},
{
    "question": "How can students travel from Logan International Airport to New Hampshire?",
    "expected_answer": "They can take the Boston Express or Concord Coach bus services, which cost around $25.",
    "retrieval_context": [
        "They can take the Boston Express or Concord Coach bus services, which cost around $25."
    ]
},
{
    "question": "What should students carry in their carry-on bag when traveling?",
    "expected_answer": "Passport, F-1 visa, I-20 form, SEVIS receipt, admission letter, contact details of OISS, and cash/traveler’s checks.",
    "retrieval_context": [
        "Passport, F-1 visa, I-20 form, SEVIS receipt, admission letter, contact details of OISS, and cash/traveler’s checks."
    ]
},
{
    "question": "What does OISS stand for?",
    "expected_answer": "Office of International Students & Scholars.",
    "retrieval_context": [
        "The Office of International Students and Scholars (OISS)"
    ]
},
{
    "question": "Where is OISS located?",
    "expected_answer": "It is located on the UNH Durham campus.",
    "retrieval_context": [
        "The Office of International Students and Scholars is located on the UNH Durham campus."
    ]
},
{
    "question": "Do international students need to check in before orientation?",
    "expected_answer": "No, the OISS immigration check-in will take place during orientation.",
    "retrieval_context": [
        "The OISS immigration check-in will take place during orientation, students are not required to check in at UNH Manchester or with OISS before orientation."
    ]
},
{
    "question": "What issues does OISS assist with?",
    "expected_answer": "Immigration advising, including I-20, visa, and U.S. employment questions.",
    "retrieval_context": [
        "OISS provides immigration advising and support for international students. The Office of International Students and Scholars is located on the UNH Durham campus. OISS holds monthly office hours at UNH Manchester during the fall and spring semester, office hours and dates are posted on campus and virtually."
    ]
},
{
    "question": "What immunizations are required for UNH students?",
    "expected_answer": "MMR, Meningococcal ACWY, Tdap, and Chicken Pox (Varicella).",
    "retrieval_context": [
        "Required Immunizations 1. Measles, Mumps, Rubella (MMR): 2 doses at least 28 days apart, initiated after 12 months of age, or immune titer. 2. Meningococcal (ACWY): 1 dose required within 5 years of enrollment; a booster dose required if initial dose administered prior to age 16. 3. Tetanus, Diphtheria, Pertussis (Tdap): within 10 years, after completion of primary series. 4. Chicken Pox (Varicella): two doses of vaccine, separated by four to eight weeks, or immune titer."
    ]
},
{
    "question": "Do graduate students need a physical exam?",
    "expected_answer": "No, a physical exam is not required for graduate students.",
    "retrieval_context": [
        "Physical Exams are not required for graduate students."
    ]
},
{
    "question": "What is the tuberculosis (TB) requirement for students?",
    "expected_answer": "Students must complete TB testing before arrival.",
    "retrieval_context": [
        "Tuberculosis Requirement Students must have TB testing done prior to arrival to rule out an active infection of Tuberculosis. Please refer to the Tuberculosis Screening Form for the various acceptable methods of testing and what to do if your results come back positive."
    ]
},
{
    "question": "Do international students need to buy health insurance?",
    "expected_answer": "Yes, F-1 students must purchase health insurance through UNH Student Health Benefits Plan (SHBP).",
    "retrieval_context": [
        "UNH policy requires all F-1 students to purchase health insurance through UNH."
    ]
},
{
    "question": "How many credit hours must international graduate students enroll in per semester?",
    "expected_answer": "A minimum of 9 credit hours.",
    "retrieval_context": [
        "International graduate students must maintain their full-time student status by registering for a minimum of 9 credit hours per semester."
    ]
},
{
    "question": "When are tuition bills posted?",
    "expected_answer": "Spring tuition bills are posted on August 10th and are due September 1st.",
    "retrieval_context": [
        "Spring tuition bills will post August 10th and are due September 1st."
    ]
},
{
    "question": "What happens if students fail to pay their tuition on time?",
    "expected_answer": "A late fee of 2% or $100 (whichever is lower) will be charged monthly.",
    "retrieval_context": [
        "A late fee will be charged monthly for any unpaid balance. The late fee will be calculated as 2% of billed charges or $100, whichever is lower. Late fees will be billed monthly on the 10th of every month and due on the 1st of the following month."
    ]
},
{
    "question": "How can i Contact any Departments in UNH?",
    "expected_answer": "Students can contact any one through this link details, 'https://www.unh.edu/about/contact-us.'",
    "retrieval_context": [
        "Students can contact any one through this link details, 'https://www.unh.edu/about/contact-us.'"
    ]
},
{
    "question": "Does UNH Manchester offer on-campus housing?",
    "expected_answer": "No, students must rent apartments off-campus.",
    "retrieval_context": [
        "No, UNH Manchester does not have on-campus housing. Students typically rent apartments near campus or along bus routes."
    ]
},
{
    "question": "What should students check before signing a lease?",
    "expected_answer": "They should check the apartment’s condition, compliance certificate, online reviews, and lease terms.",
    "retrieval_context": [
        "They should check the apartment’s condition, compliance certificate, online reviews, and lease terms."
    ]
},
{
    "question": "What is a security deposit?",
    "expected_answer": "An amount paid upfront to cover potential property damage or cleaning costs.",
    "retrieval_context": [
        "Security deposit costs vary but are generally limited to the cost of the first and last month's rent."
    ]
},
{
    "question": "What is renters’ insurance?",
    "expected_answer": "Insurance that protects tenants from financial loss due to damage or theft of personal property.",
    "retrieval_context": [
        "Renters Insurance protects tenants living in rentals from financial loss due to damage or destruction of personal property."
    ]
},
{
    "question": "What are some recommended apartment complexes near UNH Manchester?",
    "expected_answer": "Colonial Village Apartments, Greenview Apartments, Halstead Countryside, The Lofts at Millwest, and The Residences at Manchester Place.",
    "retrieval_context": [
        "Colonial Village Apartments, Greenview Apartments, Halstead Countryside, The Lofts at Millwest, and The Residences at Manchester Place."
    ]
},
{
    "question": "What is the suggested amount of money students should bring upon arrival?",
    "expected_answer": "Students should bring around $500 for incidental expenses, with $100 in cash.",
    "retrieval_context": [
        "Students should bring around $500 for incidental expenses, with $100 in cash."
    ]
},
{
    "question": "What is the UNH Student Health Benefits Plan (SHBP)?",
    "expected_answer": "A mandatory health insurance plan for F-1 students to cover medical expenses in the U.S.You can refer further details through the link https://www.unh.edu/health/",
    "retrieval_context": [
        "UNH policy requires all F-1 students to purchase health insurance through UNH."
    ]
},
{
    "question": "What services does the Technology Help Desk provide?",
    "expected_answer": "They assist with claiming USNH accounts, email access, and troubleshooting technical issues.",
    "retrieval_context": [
        "IT questions (such as claiming your USNH account, email, etc.) are directed to the Technology Help Desk."
    ]
},
{
    "question": "What is the recommended hardware specification for a laptop at UNH?",
    "expected_answer": "Intel Core i7 processor, 16GB RAM, 512+ GB SSD, Wi-Fi 6 capability.",
    "retrieval_context": [
        "A laptop computer will be needed for the first day of orientation and for the duration of your degree program, a cell phone or a tablet/iPad will work for many situations, but not everything."
    ]
},
{
    "question": "Are students allowed to work while studying in the U.S.?",
    "expected_answer": "Yes, but employment opportunities are limited, and students should not expect to support themselves financially.",
    "retrieval_context": [
        "Yes, but employment opportunities are limited, and students should not expect to support themselves financially."
    ]
},
{
    "question": "How can i know the faculty details of UNH ?",
    "expected_answer": "You can know details of every faculty member in unh for more details refer this link 'https://mobile.unh.edu/UNHMobile/directory/facultystaff.jsp.'",
    "retrieval_context": [
        "You can know details of every faculty member in unh for more details refer this link 'https://mobile.unh.edu/UNHMobile/directory/facultystaff.jsp.'"
    ]
},
{
    "question": "What are the student services Options in UNH?",
    "expected_answer": "You can refer this link for student services options student services : 'https://manchester.unh.edu/academics/student-services.'",
    "retrieval_context": [
        "You can refer this link for student services options student services : 'https://manchester.unh.edu/academics/student-services.'"
    ]
},
{
    "question": "How can students contact OISS?",
    "expected_answer": "Students can contact OISS at (603) 826-1288 or via email at oiss@unh.edu.",
    "retrieval_context": [
        "Students can contact OISS at (603) 826-1288 or via email at oiss@unh.edu."
    ]
},
{
    "question": "Does OISS assist with housing and financial aid?",
    "expected_answer": "No, OISS does not provide housing or financial aid assistance. They focus on immigration and visa matters.",
    "retrieval_context": [
        "OISS does not provide housing or financial aid assistance. They focus on immigration and visa matters."
    ]
},
{
    "question": "Do students need to check in with OISS before orientation?",
    "expected_answer": "No, the OISS immigration check-in will take place during orientation.",
    "retrieval_context": [
        "The OISS immigration check-in will take place during orientation, students are not required to check in at UNH Manchester or with OISS before orientation."
    ]
},
{
    "question": "Can OISS help students with employment-related visa questions?",
    "expected_answer": "Yes, OISS provides guidance on work authorization and employment-related visa matters.",
    "retrieval_context": [
        "OISS provides immigration advising and support for international students. The Office of International Students and Scholars is located on the UNH Durham campus. OISS holds monthly office hours at UNH Manchester during the fall and spring semester, office hours and dates are posted on campus and virtually."
    ]
},
{
    "question": "What should students do if they have visa-related questions?",
    "expected_answer": "All visa-related questions should be directed to OISS, not Admissions or the Graduate School.",
    "retrieval_context": [
        "All visa-related questions should be directed to OISS, not Admissions or the Graduate School."
    ]
},
{
    "question": "When does OISS hold office hours at UNH Manchester?",
    "expected_answer": "OISS holds monthly office hours at UNH Manchester during the fall and spring semesters.",
    "retrieval_context": [
        "OISS holds monthly office hours at UNH Manchester during the fall and spring semester, office hours and dates are posted on campus and virtually."
    ]
},
{
    "question": "What topics should students NOT ask OISS about?",
    "expected_answer": "OISS does not assist with course registration, housing, or financial aid matters.",
    "retrieval_context": [
        "OISS does not provide housing or financial aid assistance. They focus on immigration and visa matters."
    ]
},
{
    "question": "What is the tuition payment deadline for Fall 2025?",
    "expected_answer": "The tuition payment deadline is September 1, 2025.",
    "retrieval_context": [
        "Spring tuition bills will post August 10th and are due September 1st."
    ]
},
{
    "question": "How can students view their tuition bill?",
    "expected_answer": "Students can view their tuition bill by logging into WebCat and selecting the Billing section. You can refer this link for further details https://manchester.unh.edu/admissions/tuition-costs.",
    "retrieval_context": [
        "Students can view their bill on WebCat under the Billing section."
    ]
},
{
    "question": "How often are late fees charged for unpaid tuition?",
    "expected_answer": "Late fees are charged on the 10th of every month and due on the 1st of the following month.",
    "retrieval_context": [
        "Late fees will be billed monthly on the 10th of every month and due on the 1st of the following month."
    ]
},
{
    "question": "What happens if a scholarship has not been applied to a student’s tuition bill?",
    "expected_answer": "Students should pay the tuition bill, deducting the $1,000 scholarship award, before the deadline.",
    "retrieval_context": [
        "Students should pay the tuition bill, deducting the $1,000 scholarship award, before the deadline."
    ]
},
{
    "question": "Does UNH send paper tuition bills through the mail?",
    "expected_answer": "No, tuition bills are posted online to students' WebCat accounts.",
    "retrieval_context": [
        "Tuition bills are posted online to students' WebCat accounts."
    ]
},
{
    "question": "How can students pay their tuition bill?",
    "expected_answer": "Students can pay their tuition online through the UNH billing and payment system in WebCat.",
    "retrieval_context": [
        "Students can pay their tuition online through the UNH billing and payment system in WebCat."
    ]
},
{
    "question": "Who should students contact for tuition and billing-related questions?",
    "expected_answer": "Students should contact Student Accounts at (603) 641-4137 or Student.Accounts@unh.edu.",
    "retrieval_context": [
        "Students should contact Student Accounts at (603) 641-4137 or Student.Accounts@unh.edu."
    ]
},
{
    "question": "What payment options are available for tuition?",
    "expected_answer": "Students can view billing statements, enroll in payment plans, and make payments through the online system.",
    "retrieval_context": [
        "Students can view billing statements, enroll in payment plans, and make payments through the online system."
    ]
},
{
    "question": "What happens if I arrive late for orientation? Is there a way to catch up on missed sessions?",
    "expected_answer": "In-person attendance is mandatory. If you anticipate arriving late, contact the relevant department as soon as possible for guidance on how to catch up on missed sessions.",
    "retrieval_context": [
        "In-person attendance is required, please plan your travel accordingly arriving in the U.S. shortly before the 18th."
    ]
},
{
    "question": "Is there a virtual option for orientation if I am unable to attend in person?",
    "expected_answer": "No, orientation is in-person and mandatory. You must plan your travel accordingly to be present from August 18, 2025.",
    "retrieval_context": [
        "In-person attendance is required, please plan your travel accordingly arriving in the U.S. shortly before the 18th."
    ]
},
{
    "question": "What transportation options are available from Logan Airport to UNH Manchester?",
    "expected_answer": "The Boston Express Bus (Concord Coach Lines) travels from Logan Airport to New Hampshire regularly. The fare is about $25. From the bus stop, you can take an Uber or Lyft to your final destination.",
    "retrieval_context": [
        "They can take the Boston Express or Concord Coach bus services, which cost around $25."
    ]
},
{
    "question": "Does UNH Manchester provide on-campus housing for international students?",
    "expected_answer": "No, UNH Manchester does not have on-campus housing. Students typically rent apartments near campus or along bus routes.",
    "retrieval_context": [
        "No, UNH Manchester does not have on-campus housing. Students typically rent apartments near campus or along bus routes."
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