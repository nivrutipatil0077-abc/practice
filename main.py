
import os
import json
import random
import datetime
import ast
import operator
from IPython.display import display, Audio

NOTES_FILE = "notes.json"

def speak(text):
    print("🤖 AI:", text)

def load_notes():
    if os.path.exists(NOTES_FILE):
        with open(NOTES_FILE, "r") as f:
            return json.load(f)
    return []

def save_note(note):
    notes = load_notes()
    notes.append(note)

    with open(NOTES_FILE, "w") as f:
        json.dump(notes, f, indent=4)

def calculator(expression):
    allowed = {
        ast.Add: operator.add,
        ast.Sub: operator.sub,
        ast.Mult: operator.mul,
        ast.Div: operator.truediv,
        ast.Pow: operator.pow,
        ast.Mod: operator.mod
    }

    def evaluate(node):
        if isinstance(node, ast.Constant) and type(node.value) in (int, float):
            return node.value

        if isinstance(node, ast.BinOp) and type(node.op) in allowed:
            return allowed[type(node.op)](
                evaluate(node.left), evaluate(node.right)
            )

        raise ValueError("Invalid calculation")

    return evaluate(ast.parse(expression, mode="eval").body)
    
def assistant():
    speak("Hello! Your Python assistant is ready.")

    while True:
        command = input("\nYou: ").strip()
        lower = command.lower()

        if not command:
            continue

        if lower in ["exit", "quit", "bye"]:
            speak("Goodbye!")
            break

        elif lower == "hello" or lower == "hi":
            speak("Hello! How can I help you?")

        elif lower.startswith("i am "):
            name = command[5:].strip()
            speak("Nice to meet you, " + name + "!")

        elif lower == "what are you doing":
            speak("I am waiting for your commands.")

        elif lower == "time":
            speak(datetime.datetime.now().strftime("%I:%M %p"))

        elif lower == "date":
            speak(str(datetime.date.today()))

        elif lower.startswith("calculate "):
            try:
                speak(str(calculator(command[10:])))
            except Exception:
                speak("Invalid calculation")

        elif lower.startswith("note "):
            save_note(command[5:])
            speak("Note saved successfully!")

        elif lower == "show notes":
            notes = load_notes()
            for i, note in enumerate(notes, 1):
                print(i, note)
            if not notes:
                speak("No notes found")

        elif lower == "clear notes":
            with open(NOTES_FILE, "w") as f:
                json.dump([], f)
            speak("Notes cleared")

        else:
            speak("Sorry, I don't understand this command.")

assistant()
