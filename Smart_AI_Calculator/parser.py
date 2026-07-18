import re

def parse_input(user_input):
    text = user_input.lower().strip()

    remove_words = [
        "what is",
        "calculator",
        "please",
        "?",
    ]

    for word in remove_words:
        text = text.replace(word, "")

    replacements = {
        "plus": "+",
        "add": "+",
        "minus": "-",
        "subtract": "-",
        "times": "*",
        "multiplies": "*",
        "multiply": "*",
        "x": "*",
        "divided by": "/",
        "divide": "/",
        "power": "**",
        "raised to": "**",
    }    

    for old, new in replacements.items():
        text = text.replace(old, new)

    return text.strip()    