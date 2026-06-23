# questions.py
# ─────────────────────────────────────────────────────────────────────────────
# This file stores all interview questions organized by job role.
# To add a new role: copy any block below and change the key + questions list.
# ─────────────────────────────────────────────────────────────────────────────

QUESTIONS = {
    "Software Engineer": [
        "Tell me about yourself and your programming background.",
        "Explain the difference between a list and a tuple in Python.",
        "What is Object-Oriented Programming? Give a real-world example.",
        "How do you approach debugging a complex piece of code?",
        "Describe a challenging project you built and what you learned from it.",
        "What is the time complexity of binary search and why?",
        "How do you ensure your code is clean and maintainable?",
        "Explain REST APIs — what are they and how have you used them?",
    ],

    "Data Scientist": [
        "Walk me through your data science workflow from raw data to insights.",
        "What is the difference between supervised and unsupervised learning?",
        "How do you handle missing values in a dataset?",
        "Explain overfitting — how do you detect and prevent it?",
        "What evaluation metrics would you use for a classification problem?",
        "Describe a data project where your findings had real business impact.",
        "What is the difference between correlation and causation?",
        "How would you explain a machine learning model to a non-technical stakeholder?",
    ],

    "Product Manager": [
        "How do you prioritize features when everything feels equally important?",
        "Describe a product you admire. What would you improve about it?",
        "Walk me through how you would define success metrics for a new feature.",
        "How do you handle disagreements between engineering and design teams?",
        "Tell me about a product decision you made with limited data.",
        "What frameworks do you use for product roadmapping?",
        "How do you gather and synthesize user feedback?",
        "Describe your process for writing a Product Requirements Document (PRD).",
    ],

    "UX Designer": [
        "Walk me through your design process from brief to final deliverable.",
        "How do you conduct user research on a tight deadline?",
        "Describe a time when user testing changed your design direction entirely.",
        "How do you balance aesthetic preferences with usability?",
        "What tools do you use for wireframing and prototyping?",
        "How do you present design decisions to stakeholders who disagree?",
        "Explain the difference between UX and UI design.",
        "How do you design for accessibility?",
    ],

    "Marketing Manager": [
        "How do you measure the success of a marketing campaign?",
        "Describe a campaign you ran that didn't perform as expected. What did you learn?",
        "How do you identify and target your ideal customer profile?",
        "What digital marketing channels have you found most effective and why?",
        "How do you align marketing strategy with overall business goals?",
        "Walk me through how you would launch a new product in a competitive market.",
        "How do you create compelling content for different audience segments?",
        "What is your approach to A/B testing?",
    ],

    "DevOps Engineer": [
        "Explain the concept of CI/CD and why it matters.",
        "What is the difference between Docker and Kubernetes?",
        "How do you monitor application health in production?",
        "Describe how you would set up a zero-downtime deployment.",
        "What is Infrastructure as Code and which tools have you used?",
        "How do you handle secrets and credentials securely?",
        "Walk me through how you'd diagnose a sudden spike in server CPU usage.",
        "What is your approach to disaster recovery planning?",
    ],

    "Frontend Developer": [
        "Explain the difference between let, const, and var in JavaScript.",
        "What is the Virtual DOM and why does React use it?",
        "How do you optimize a slow-loading web page?",
        "Explain CSS specificity with an example.",
        "What is responsive design and how do you implement it?",
        "How do you manage state in a large React application?",
        "What accessibility best practices do you follow when building UIs?",
        "Describe how you would approach cross-browser compatibility issues.",
    ],

    "Machine Learning Engineer": [
        "What is the difference between a data scientist and an ML engineer?",
        "How do you take a model from a Jupyter notebook to production?",
        "Explain the bias-variance tradeoff in your own words.",
        "What is feature engineering and why is it important?",
        "How do you monitor a deployed ML model for drift?",
        "Describe your experience with MLOps tools and pipelines.",
        "What are embeddings and where are they used?",
        "How would you design a recommendation system from scratch?",
    ],
}


def get_roles():
    """Returns a sorted list of all available job roles."""
    return sorted(QUESTIONS.keys())


def get_questions(role: str):
    """
    Returns the list of questions for a given role.
    Falls back to an empty list if the role isn't found.
    """
    return QUESTIONS.get(role, [])
