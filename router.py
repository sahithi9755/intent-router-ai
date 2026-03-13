from logger import log_request


def route_and_respond(message, intent_data):

    intent = intent_data["intent"]

    if intent == "unclear":
        response = "Could you clarify your request? Are you asking about coding, data analysis, writing, or career advice?"

    elif intent == "code":
        response = """You can sort a list in Python using the built-in sorted() function.

Example:
my_list = [5, 2, 9, 1]

sorted_list = sorted(my_list)

print(sorted_list)
"""

    elif intent == "data":
        response = """When analyzing numbers, you can calculate statistics such as mean, median, and standard deviation.
Visualizations like bar charts or histograms help understand patterns in the data.
"""

    elif intent == "writing":
        response = """To improve writing clarity:
- Avoid long sentences
- Remove filler words
- Use active voice
- Ensure each sentence communicates one clear idea.
"""

    elif intent == "data":
        response = """To calculate the average (mean):

    Add all numbers and divide by the total count.

    Example for your numbers:

    (12 + 45 + 23 + 67 + 34) / 5 = 36.2

    So the average is 36.2.
    """

    elif intent == "career":
        response = """To give better career advice, I need more information.
What field are you interested in and what is your current experience level?
"""

    else:
        response = "I'm not sure what you need. Could you clarify your request?"

    log_request(intent_data, message, response)

    return response