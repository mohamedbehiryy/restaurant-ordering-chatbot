import re
import uuid

from config_loader import load_intents
from history_manager import HistoryManager
from intent_detector import detect_intent

try:
    from openai_intent_detector import detect_with_openai
except ImportError:
    detect_with_openai = None


# Controls the restaurant chatbot conversation flow.
class ConversationEngine:
    # Creates a new conversation engine with empty history and order data.
    def __init__(self):
        self.config = load_intents()
        self.history = HistoryManager()
        self.session_id = str(uuid.uuid4())
        self.reset_conversation()

    # Resets the whole conversation back to the beginning.
    def reset_conversation(self):
        self.state = "start"
        self.fallback_count = 0

        self.order = {
            "customer_name": None,
            "order_type": None,
            "table_number": None,
            "delivery_address": None,
            "burger": None,
            "side": None,
            "drink": None
        }

        self.history.reset_history()

    # Handles one user message and returns one bot reply.
    def handle_message(self, user_text):
        user_text = self.clean_text(user_text)

        if not user_text:
            return self.reply(self.get_response("empty_message"))

        self.history.add_message("user", user_text)

        if self.state == "start":
            bot_text = self.start_conversation()

        elif self.state == "ask_name":
            bot_text = self.save_name(user_text)

        elif self.state == "ask_order_type":
            bot_text = self.save_order_type(user_text)

        elif self.state == "ask_table_number":
            bot_text = self.save_table_number(user_text)

        elif self.state == "ask_address":
            bot_text = self.save_address(user_text)

        elif self.state == "choose_burger":
            bot_text = self.save_burger(user_text)

        elif self.state == "choose_side":
            bot_text = self.save_side(user_text)

        elif self.state == "choose_drink":
            bot_text = self.save_drink(user_text)

        elif self.state == "confirm_order":
            bot_text = self.confirm_order(user_text)

        elif self.state == "finished":
            bot_text = self.after_finished(user_text)

        else:
            bot_text = self.hard_fallback()

        return self.reply(bot_text)

    # Generic GPT fallback: returns a validated normalized_value, or None if unusable.
    def gpt_extract(self, user_text, allowed_values=None):
        if detect_with_openai is None:
            return None

        result = detect_with_openai(
            user_text=user_text,
            current_state=self.state,
            allowed_values=allowed_values,
            session_id=self.session_id,
        )

        if result.get("intent") != "extracted":
            return None

        if result.get("confidence", 0.0) < 0.70:
            return None

        return result.get("normalized_value")

    # Starts the conversation and asks for the user's name.
    def start_conversation(self):
        self.state = "ask_name"
        self.fallback_count = 0
        return self.get_response("start")

    # Saves the user's name and asks for dine-in or delivery.
    def save_name(self, user_text):
        name = self.extract_name(user_text)

        if name is None:
            gpt_name = self.gpt_extract(user_text)
            if isinstance(gpt_name, str) and gpt_name.strip().isalpha():
                name = gpt_name.strip().capitalize()

        if name is None:
            return self.soft_fallback(self.get_response("missing_name"))

        self.order["customer_name"] = name
        self.state = "ask_order_type"
        self.fallback_count = 0

        return self.get_response("provide_name").format(name=name)

    # Saves whether the user wants dine-in or delivery.
    def save_order_type(self, user_text):
        intent = detect_intent(
            user_text,
            config=self.config,
            allowed_tags=["dine_in", "delivery"]
        )

        if intent not in ["dine_in", "delivery"]:
            gpt_value = self.gpt_extract(user_text, allowed_values=["dine-in", "delivery"])

            if gpt_value == "dine-in":
                intent = "dine_in"
            elif gpt_value == "delivery":
                intent = "delivery"

        if intent == "dine_in":
            self.order["order_type"] = "dine-in"
            self.state = "ask_table_number"
            self.fallback_count = 0
            return self.get_response("ask_table_number")

        if intent == "delivery":
            self.order["order_type"] = "delivery"
            self.state = "ask_address"
            self.fallback_count = 0
            return self.get_response("ask_address")

        return self.soft_fallback(self.get_response("ask_order_type_fallback"))

    # Saves the table number for dine-in orders.
    def save_table_number(self, user_text):
        table_number = self.extract_table_number(user_text)

        if table_number is None:
            gpt_value = self.gpt_extract(user_text)
            if gpt_value is not None:
                table_number = str(gpt_value).strip()

        if table_number is None:
            table_number = user_text

        self.order["table_number"] = table_number
        self.state = "choose_burger"
        self.fallback_count = 0

        return self.get_response("ask_burger")

    # Saves the delivery address for delivery orders.
    def save_address(self, user_text):
        self.order["delivery_address"] = user_text
        self.state = "choose_burger"
        self.fallback_count = 0

        return self.get_response("ask_burger")

    # Saves the selected burger.
    def save_burger(self, user_text):
        burger = self.detect_menu_item(user_text, "burgers")

        if burger is None:
            burger = self.gpt_extract(user_text, allowed_values=self.menu_names("burgers"))

        if burger is None:
            return self.soft_fallback(self.get_response("burger_fallback"))

        self.order["burger"] = burger
        self.state = "choose_side"
        self.fallback_count = 0

        return self.get_response("ask_side")

    # Saves the selected side.
    def save_side(self, user_text):
        side = self.detect_menu_item(user_text, "sides")

        if side is None:
            side = self.gpt_extract(user_text, allowed_values=self.menu_names("sides"))

        if side is None:
            return self.soft_fallback(self.get_response("side_fallback"))

        self.order["side"] = side
        self.state = "choose_drink"
        self.fallback_count = 0

        return self.get_response("ask_drink")

    # Saves the selected drink and asks for confirmation.
    def save_drink(self, user_text):
        drink = self.detect_menu_item(user_text, "drinks")

        if drink is None:
            drink = self.gpt_extract(user_text, allowed_values=self.menu_names("drinks"))

        if drink is None:
            return self.soft_fallback(self.get_response("drink_fallback"))

        self.order["drink"] = drink
        self.state = "confirm_order"
        self.fallback_count = 0

        return self.get_response("confirm_order").format(summary=self.order_summary())

    # Confirms or restarts the order.
    def confirm_order(self, user_text):
        intent = detect_intent(
            user_text,
            config=self.config,
            allowed_tags=["confirm_yes", "confirm_no"]
        )

        if intent not in ["confirm_yes", "confirm_no"]:
            intent = self.gpt_extract(user_text, allowed_values=["confirm_yes", "confirm_no"])

        if intent == "confirm_yes":
            self.state = "finished"
            self.fallback_count = 0
            return self.get_response("order_placed")

        if intent == "confirm_no":
            self.reset_conversation()
            self.state = "ask_name"
            return self.get_response("restart_order")

        return self.soft_fallback(self.get_response("confirm_fallback"))

    # Handles messages after the order is already finished.
    def after_finished(self, user_text):
        intent = detect_intent(
            user_text,
            config=self.config,
            allowed_tags=["new_order"]
        )

        if intent == "new_order":
            self.reset_conversation()
            self.state = "ask_name"
            return self.get_response("new_order")

        return self.get_response("already_finished")

    # Creates a soft fallback, and hard-resets after too many failed attempts.
    def soft_fallback(self, message):
        self.fallback_count += 1

        if self.fallback_count >= 3:
            return self.hard_fallback()

        return message

    # Restarts the conversation after repeated misunderstanding.
    def hard_fallback(self):
        self.reset_conversation()
        self.state = "ask_name"

        return self.get_response("hard_fallback")

    # Saves the bot reply and returns the result for Flask/WebSocket later.
    def reply(self, bot_text):
        bot_message = self.history.add_message("bot", bot_text)

        return {
            "reply": bot_message,
            "state": self.state,
            "order": self.order,
            "history": self.history.get_history()
        }

    # Detects a menu item from the user's text.
    def detect_menu_item(self, text, category):
        for item in self.config.get("menu", {}).get(category, []):
            keywords = item.get("keywords", [])

            if item.get("name", "").startswith("No ") and self.has_keyword(text, keywords):
                return item.get("name")

            if self.has_keyword(text, keywords) and not self.is_rejected_choice(text, keywords):
                return item.get("name")

        return None

    # Returns the exact allowed menu item names for one category.
    def menu_names(self, category):
        return [item.get("name") for item in self.config.get("menu", {}).get(category, [])]

    # Creates a readable summary of the current order.
    def order_summary(self):
        lines = [
            f"Customer: {self.order['customer_name']}",
            f"Order type: {self.order['order_type']}"
        ]

        if self.order["order_type"] == "dine-in":
            lines.append(f"Table number: {self.order['table_number']}")

        if self.order["order_type"] == "delivery":
            lines.append(f"Delivery address: {self.order['delivery_address']}")

        lines.append(f"Burger: {self.order['burger']}")
        lines.append(f"Side: {self.order['side']}")
        lines.append(f"Drink: {self.order['drink']}")

        return "\n".join(lines)

    # Returns the current order dictionary.
    def get_order_summary(self):
        return self.order

    # Returns the full message history.
    def get_history(self):
        return self.history.get_history()

    # Returns export-ready history data.
    def export_history(self):
        return self.history.export_history()

    # Extracts a simple customer name from natural user text.
    def extract_name(self, text):
        text = self.clean_text(text)

        for pattern in self.config.get("name_patterns", []):
            match = re.search(pattern, text)
            if match:
                return match.group(1).capitalize()

        cleaned_text = text.replace(",", " ").replace(".", " ").strip()

        for greeting in self.intent_keywords("greeting"):
            if cleaned_text == greeting:
                cleaned_text = ""
                break

            if cleaned_text.startswith(greeting + " "):
                cleaned_text = cleaned_text[len(greeting):].strip()
                break

        words = cleaned_text.split()

        if len(words) == 1 and words[0].isalpha():
            return words[0].capitalize()

        return None

    # Extracts a table number made only of digits from the user's text.
    def extract_table_number(self, text):
        match = re.search(r"\d+", text)

        if match:
            return match.group(0)

        return None

    # Checks if the user is rejecting an option instead of choosing it.
    def is_rejected_choice(self, text, keywords):
        for negative in self.config.get("negative_phrases", []):
            for keyword in keywords:
                if negative in text and keyword in text:
                    return True

        return False

    # Returns configured keywords for one intent tag.
    def intent_keywords(self, tag):
        for intent in self.config.get("intents", []):
            if intent.get("tag") == tag:
                return intent.get("keywords", [])

        return []

    # Returns one configured response by key.
    def get_response(self, key):
        return self.config.get("responses", {}).get(key, "")

    # Checks whether any keyword exists inside the text.
    def has_keyword(self, text, keywords):
        for keyword in keywords:
            if keyword in text:
                return True

        return False

    # Cleans user text before checking it.
    def clean_text(self, text):
        if text is None:
            return ""

        return str(text).strip().lower()