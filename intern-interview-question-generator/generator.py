def generate_questions(profile, job_desc):
    
    prompt = f"""
    You are an AI hiring assistant.

    Candidate Profile:
    {profile}

    Job Description:
    {job_desc}

    Generate:
    1. 5 technical interview questions
    2. 5 behavioral questions
    3. 3 skill-gap questions
    """

    # Simulated output (you can replace with OpenAI API later)
    return {
        "technical": [
            "Explain Python lists vs tuples",
            "What is machine learning?",
            "Explain REST APIs",
            "What is overfitting?",
            "What is Git used for?"
        ],
        "behavioral": [
            "Tell me about a challenge you faced",
            "How do you handle deadlines?",
            "Describe teamwork experience",
            "How do you learn new skills?",
            "How do you handle failure?"
        ],
        "skill_gap": [
            "You should improve SQL skills",
            "Practice API integration",
            "Learn data structures"
        ]
    }