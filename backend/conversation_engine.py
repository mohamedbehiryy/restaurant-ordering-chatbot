from history_manager import HistoryManager


# Controls the restaurant chatbot conversation flow.
class ConversationEngine:
    # Creates a new conversation engine with empty history and order data.
    def __init__(self):
        self.history = HistoryManager()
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
            return self.reply("Please write something so I can help you.")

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

    # Starts the conversation and asks for the user's name.
    def start_conversation(self):
        self.state = "ask_name"
        self.fallback_count = 0
        return "Welcome to Shubak! May I have your name please?"

    # Saves the user's name and asks for dine-in or delivery.
    def save_name(self, user_text):
        self.order["customer_name"] = user_text.title()
        self.state = "ask_order_type"
        self.fallback_count = 0

        return f"Nice to meet you, {self.order['customer_name']}! Are you dining in or would you like delivery?"

    # Saves whether the user wants dine-in or delivery.
    def save_order_type(self, user_text):
        if self.has_keyword(user_text, ["dine in", "dine-in", "here", "inside", "table", "eat here"]):
            self.order["order_type"] = "dine-in"
            self.state = "ask_table_number"
            self.fallback_count = 0
            return "Perfect! What is your table number?"

        if self.has_keyword(user_text, ["delivery", "deliver", "home", "address", "takeaway", "take away"]):
            self.order["order_type"] = "delivery"
            self.state = "ask_address"
            self.fallback_count = 0
            return "Great! What is your delivery address?"

        return self.soft_fallback("Please choose either dine-in or delivery.")

    # Saves the table number for dine-in orders.
    def save_table_number(self, user_text):
        self.order["table_number"] = user_text
        self.state = "choose_burger"
        self.fallback_count = 0

        return "Thank you. What burger would you like? We have Classic, Cheese, BBQ, Spicy, and Veggie."

    # Saves the delivery address for delivery orders.
    def save_address(self, user_text):
        self.order["delivery_address"] = user_text
        self.state = "choose_burger"
        self.fallback_count = 0

        return "Thank you. What burger would you like? We have Classic, Cheese, BBQ, Spicy, and Veggie."

    # Saves the selected burger.
    def save_burger(self, user_text):
        burger = self.detect_burger(user_text)

        if burger is None:
            return self.soft_fallback("Please choose Classic, Cheese, BBQ, Spicy, or Veggie.")

        self.order["burger"] = burger
        self.state = "choose_side"
        self.fallback_count = 0

        return "Great choice. Would you like French Fries, Onion Rings, Coleslaw, or no side?"

    # Saves the selected side.
    def save_side(self, user_text):
        side = self.detect_side(user_text)

        if side is None:
            return self.soft_fallback("Please choose French Fries, Onion Rings, Coleslaw, or no side.")

        self.order["side"] = side
        self.state = "choose_drink"
        self.fallback_count = 0

        return "Got it. What would you like to drink? Coke, Water, Orange Juice, Lemonade, or no drink?"

    # Saves the selected drink and asks for confirmation.
    def save_drink(self, user_text):
        drink = self.detect_drink(user_text)

        if drink is None:
            return self.soft_fallback("Please choose Coke, Water, Orange Juice, Lemonade, or no drink.")

        self.order["drink"] = drink
        self.state = "confirm_order"
        self.fallback_count = 0

        return f"Please confirm your order:\n{self.order_summary()}\n\nShould I place this order?"

    # Confirms or restarts the order.
    def confirm_order(self, user_text):
        if self.has_keyword(user_text, ["yes", "confirm", "place", "correct", "ok", "okay", "sure"]):
            self.state = "finished"
            self.fallback_count = 0
            return "Perfect! Your order has been placed. Thank you for ordering from Shubak."

        if self.has_keyword(user_text, ["no", "cancel", "wrong", "restart", "start over"]):
            self.reset_conversation()
            self.state = "ask_name"
            return "No problem. Let us start again. May I have your name please?"

        return self.soft_fallback("Please answer with yes to place the order, or no to restart.")

    # Handles messages after the order is already finished.
    def after_finished(self, user_text):
        if self.has_keyword(user_text, ["new", "again", "restart", "another order"]):
            self.reset_conversation()
            self.state = "ask_name"
            return "Sure. Let us start a new order. May I have your name please?"

        return "Your order is already placed. Say 'new order' if you want to order again."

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

        return "I am having trouble understanding. Let us start again. May I have your name please?"

    # Saves the bot reply and returns the result for Flask/WebSocket later.
    def reply(self, bot_text):
        bot_message = self.history.add_message("bot", bot_text)

        return {
            "reply": bot_message,
            "state": self.state,
            "order": self.order,
            "history": self.history.get_history()
        }

    # Detects the burger from the user's text.
    def detect_burger(self, text):
        if "classic" in text:
            return "Classic Burger"
        if "cheese" in text:
            return "Cheese Burger"
        if "bbq" in text or "barbecue" in text:
            return "BBQ Burger"
        if "spicy" in text:
            return "Spicy Burger"
        if "veggie" in text or "vegetarian" in text:
            return "Veggie Burger"

        return None

    # Detects the side from the user's text.
    def detect_side(self, text):
        if "fries" in text:
            return "French Fries"
        if "onion" in text or "rings" in text:
            return "Onion Rings"
        if "coleslaw" in text:
            return "Coleslaw"
        if self.has_keyword(text, ["no", "none", "nothing", "no side"]):
            return "No Side"

        return None

    # Detects the drink from the user's text.
    def detect_drink(self, text):
        if "coke" in text or "cola" in text:
            return "Coke"
        if "water" in text:
            return "Water"
        if "orange" in text or "juice" in text:
            return "Orange Juice"
        if "lemonade" in text:
            return "Lemonade"
        if self.has_keyword(text, ["no", "none", "nothing", "no drink"]):
            return "No Drink"

        return None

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