from conversation_engine import ConversationEngine


def print_bot_reply(result):
    """
    Helper function to print the bot reply cleanly.
    """
    print("BOT:", result["reply"]["text"])
    print("STATE:", result["state"])
    print("-" * 60)


def run_successful_dine_in_order_test():
    """
    Simulates a complete dine-in order.
    """
    print("\nTEST 1: Successful dine-in order")
    print("=" * 60)

    engine = ConversationEngine()

    user_messages = [
        "hello",
        "Asser",
        "dine in",
        "12",
        "cheese burger",
        "fries",
        "coke",
        "yes"
    ]

    for message in user_messages:
        print("USER:", message)
        result = engine.handle_message(message)
        print_bot_reply(result)

    print("\nFINAL ORDER:")
    print(engine.get_order_summary())

    print("\nFULL HISTORY:")
    for message in engine.get_history():
        print(message)


def run_successful_delivery_order_test():
    """
    Simulates a complete delivery order.
    """
    print("\nTEST 2: Successful delivery order")
    print("=" * 60)

    engine = ConversationEngine()

    user_messages = [
        "hi",
        "Youssef",
        "delivery",
        "Deggendorf Main Street 5",
        "bbq burger",
        "onion rings",
        "lemonade",
        "confirm"
    ]

    for message in user_messages:
        print("USER:", message)
        result = engine.handle_message(message)
        print_bot_reply(result)

    print("\nFINAL ORDER:")
    print(engine.get_order_summary())


def run_fallback_test():
    """
    Simulates repeated misunderstanding to check hard fallback.
    """
    print("\nTEST 3: Fallback behavior")
    print("=" * 60)

    engine = ConversationEngine()

    user_messages = [
        "hello",
        "Asser",
        "random text 1",
        "random text 2",
        "random text 3"
    ]

    for message in user_messages:
        print("USER:", message)
        result = engine.handle_message(message)
        print_bot_reply(result)


def run_restart_after_finished_test():
    """
    Simulates placing an order, then starting a new one.
    """
    print("\nTEST 4: Restart after finished")
    print("=" * 60)

    engine = ConversationEngine()

    user_messages = [
        "hello",
        "Ecenaz",
        "dine in",
        "7",
        "classic burger",
        "no side",
        "water",
        "yes",
        "new order",
        "Behiry"
    ]

    for message in user_messages:
        print("USER:", message)
        result = engine.handle_message(message)
        print_bot_reply(result)


if __name__ == "__main__":
    run_successful_dine_in_order_test()
    run_successful_delivery_order_test()
    run_fallback_test()
    run_restart_after_finished_test()