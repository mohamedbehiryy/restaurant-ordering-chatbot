from config_loader import load_intents


def detect_intent(user_text):
    intents = load_intents().get("intents", [])

    for intent in intents:
        for keyword in intent.get("keywords", []):
            if keyword in user_text.lower():
                return intent["tag"]

    return None
