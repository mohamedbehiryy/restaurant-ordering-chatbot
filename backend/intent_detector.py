from config_loader import load_intents


def detect_intent(user_text, config=None, allowed_tags=None):
    if config is None:
        config = load_intents()

    allowed = set(allowed_tags) if allowed_tags is not None else None
    intents = config.get("intents", [])

    for intent in intents:
        tag = intent.get("tag")

        if allowed is not None and tag not in allowed:
            continue

        for keyword in intent.get("keywords", []):
            if keyword in user_text.lower():
                return tag

    return None
