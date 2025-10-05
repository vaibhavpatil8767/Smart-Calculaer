responses = [
    "Hello, My name is Machine",
    "What may I help you?",
    "Thank You",
    "Bye-Bye",
    "Sorry, I don’t know this",
    "But next time I will surely do"
]

# Basic Operations
def add(a, b):
    return a + b

def sub(a, b):
    return a - b

def mul(a, b):
    return a * b

def div(a, b):
    if b == 0:
        return "Error: Division by Zero"
    return a / b

# Exit Function
def end():
    print(responses[2])
    print(responses[3])

# Extract Numbers from Text
def extract_num(t1):
    l1 = []
    for w in t1.split():
        try:
            l1.append(float(w))
        except:
            pass
    return l1

# Information Function
def vaibhav():
    print("Vaibhav Patil is a student of Government Polytechnic Jalgaon")
    print("He is from Jalgaon")

# Dictionary for operations
operations = {
    "ADDITION": add, "SUM": add, "ADD": add, "PLUS": add,
    "SUB": sub, "SUBTRACT": sub, "MINUS": sub,
    "MULTIPLY": mul, "PRODUCT": mul, "MULTIPLICATION": mul,
    "DIVISION": div, "DIVIDE": div
}

# Dictionary for commands
commands = {
    "VAIBHAV": vaibhav,
    "BYE": end, "BYE-BYE": end, "EXIT": end
}
