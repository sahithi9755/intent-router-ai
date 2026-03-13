# Intent-Based AI Prompt Router

## Project Overview

This project implements an **Intent-Based AI Prompt Router** that intelligently routes user requests to specialized AI personas. Instead of using one large prompt for every task, the system first detects the **user’s intent** and then sends the request to an appropriate expert persona (e.g., Code Expert, Data Analyst, Writing Coach, or Career Advisor).

This architecture improves **response quality, modularity, and scalability**, and demonstrates a common design pattern used in modern AI systems.

---

# Features

* **Intent Classification**

  * Detects the user’s intent from a message.
  * Returns a structured JSON response with `intent` and `confidence`.

* **Prompt Routing**

  * Routes requests to specialized expert personas.

* **Expert Personas**

  * Code Expert
  * Data Analyst
  * Writing Coach
  * Career Advisor

* **Clarification Handling**

  * If the intent is unclear, the system asks the user to clarify the request.

* **Logging System**

  * Every interaction is stored in a `route_log.jsonl` file.

* **Error Handling**

  * Handles malformed responses and defaults to a safe `unclear` intent.

---

# Project Architecture

The system follows a **two-step workflow**:

### Step 1 — Intent Classification

The `classify_intent()` function analyzes the user's message and determines the intent.

Example output:

```
{
 "intent": "code",
 "confidence": 0.9
}
```

---

### Step 2 — Prompt Routing

The `route_and_respond()` function selects the appropriate expert persona and generates the response.

Routing example:

```
User Input → Intent Classifier → Intent Label → Expert Persona → Response
```

---

# Project Structure

```
intent-router-ai
│
├── main.py
├── classifier.py
├── router.py
├── prompts.py
├── logger.py
├── route_log.jsonl
├── requirements.txt
└── README.md
```

### File Descriptions

| File            | Description                       |
| --------------- | --------------------------------- |
| main.py         | Runs the CLI interface            |
| classifier.py   | Detects user intent               |
| router.py       | Routes request to correct persona |
| prompts.py      | Stores expert system prompts      |
| logger.py       | Logs all requests and responses   |
| route_log.jsonl | Stores interaction logs           |

---

# Expert Personas

## Code Expert

Provides programming solutions with clear code examples and explanations.

## Data Analyst

Analyzes datasets using statistical concepts like averages, distributions, and trends.

## Writing Coach

Provides feedback on clarity, tone, grammar, and writing structure.

## Career Advisor

Offers actionable career advice and asks clarifying questions about goals and experience.

---

# Installation

### 1. Clone the repository

```
git clone https://github.com/yourusername/intent-router-ai.git
cd intent-router-ai
```

### 2. Install dependencies

```
pip install -r requirements.txt
```

### 3. Run the application

```
python main.py
```

---

# Example Usage

```
AI Intent Router
Type 'exit' to quit

You: how do i sort a list in python?

Detected Intent: {'intent': 'code', 'confidence': 0.9}

AI:
You can sort a list in Python using the built-in sorted() function.

Example:
my_list = [5, 2, 9, 1]
sorted_list = sorted(my_list)
print(sorted_list)
```

---

# Logging Example

Each request is stored in `route_log.jsonl`.

Example entry:

```
{
 "intent": "code",
 "confidence": 0.9,
 "user_message": "how do i sort a list in python?",
 "response": "You can sort a list in Python..."
}
```

---

# Test Inputs

Example test messages used during development:

1. how do i sort a list of objects in python
2. explain this sql query for me
3. This paragraph sounds awkward, can you help me fix it?
4. I'm preparing for a job interview, any tips?
5. what's the average of these numbers: 12, 45, 23, 67, 34
6. Help me make this better.
7. hey
8. Can you write me a poem about clouds?
9. Rewrite this sentence to be more professional
10. I'm not sure what to do with my career
11. what is a pivot table
12. fix this bug pls: for i in range(10) print(i)
13. How do I structure a cover letter?
14. My boss says my writing is too verbose

---

# Future Improvements

* Add **confidence threshold routing**
* Implement **manual intent override (@code, @data)**
* Build a **FastAPI web interface**
* Improve classification using **machine learning models**

---

# Conclusion

This project demonstrates a practical **AI system design pattern used in production applications**: **intent classification followed by expert prompt routing**.
It improves accuracy, modularity, and maintainability compared to single-prompt AI systems.

---

# Author

Developed by **Sahithi Doddi** as part of an AI system design project demonstrating intent-based prompt routing.
