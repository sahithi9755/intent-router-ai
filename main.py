from classifier import classify_intent
from router import route_and_respond

def main():

    print("AI Intent Router")
    print("Type 'exit' to quit\n")

    while True:

        message = input("You: ")

        if message.lower() == "exit":
            break

        intent_data = classify_intent(message)

        print("\nDetected Intent:", intent_data)

        response = route_and_respond(message, intent_data)

        print("\nAI:", response)
        print("\n")

if __name__ == "__main__":
    main()