"""
Topics Structure
Defines the hierarchical structure of topics and subtopics for question generation.
"""

# Main topics and their subtopics
TOPICS_STRUCTURE = {
    "Programming": [
        "Python Basics",
        "Functions",
        "Object-Oriented Programming (OOP)",
        "File Handling",
        "Exception Handling",
        "Modules and Packages",
        "Decorators",
        "Generators"
    ],
    
    "Data Science": [
        "NumPy",
        "Pandas",
        "Data Visualization",
        "Statistics",
        "Machine Learning Basics",
        "Feature Engineering",
        "Model Evaluation"
    ],
    
    "Web Development": [
        "HTML & CSS",
        "JavaScript Basics",
        "DOM Manipulation",
        "APIs and REST",
        "Frontend Frameworks",
        "Backend Development",
        "Databases",
        "Authentication"
    ],
    
    "Algorithms & Data Structures": [
        "Arrays and Lists",
        "Linked Lists",
        "Stacks and Queues",
        "Trees and Graphs",
        "Sorting Algorithms",
        "Searching Algorithms",
        "Dynamic Programming",
        "Recursion"
    ],
    
    "Database Management": [
        "SQL Basics",
        "Joins and Subqueries",
        "Indexing",
        "Normalization",
        "Transactions",
        "NoSQL Databases",
        "Query Optimization"
    ],
    
    "Mathematics": [
        "Algebra",
        "Calculus",
        "Linear Algebra",
        "Probability",
        "Statistics",
        "Discrete Mathematics",
        "Number Theory"
    ],
    
    "Computer Networks": [
        "OSI Model",
        "TCP/IP",
        "HTTP/HTTPS",
        "DNS",
        "Routing",
        "Network Security",
        "Protocols"
    ],
    
    "Operating Systems": [
        "Process Management",
        "Memory Management",
        "File Systems",
        "Scheduling Algorithms",
        "Deadlocks",
        "Synchronization",
        "Virtual Memory"
    ]
}

# You can easily add more topics by extending this dictionary
# Example:
# TOPICS_STRUCTURE["New Topic"] = ["Subtopic 1", "Subtopic 2", ...]
