from conversation_engine import ConversationEngine


# Runs a full dine-in order and checks every important state.
def test_dine_in_order_flow():
    engine = ConversationEngine()

    result = engine.handle_message("hello")
    assert result["state"] == "ask_name"

    result = engine.handle_message("My name is asser")
    assert result["state"] == "ask_order_type"
    assert result["order"]["customer_name"] == "Asser"

    result = engine.handle_message("dine in")
    assert result["state"] == "ask_table_number"
    assert result["order"]["order_type"] == "dine-in"

    result = engine.handle_message("12")
    assert result["state"] == "choose_burger"
    assert result["order"]["table_number"] == "12"

    result = engine.handle_message("cheese burger")
    assert result["state"] == "choose_side"
    assert result["order"]["burger"] == "Cheese Burger"

    result = engine.handle_message("fries")
    assert result["state"] == "choose_drink"
    assert result["order"]["side"] == "French Fries"

    result = engine.handle_message("coke")
    assert result["state"] == "confirm_order"
    assert result["order"]["drink"] == "Coke"

    result = engine.handle_message("yes")
    assert result["state"] == "finished"


# Runs a full delivery order and checks that delivery details are stored.
def test_delivery_order_flow():
    engine = ConversationEngine()

    engine.handle_message("hello")
    engine.handle_message("helo, i'm asser")

    result = engine.handle_message("delivery")
    assert result["state"] == "ask_address"
    assert result["order"]["order_type"] == "delivery"

    result = engine.handle_message("Deggendorf Main Street 5")
    assert result["state"] == "choose_burger"
    assert result["order"]["delivery_address"] == "deggendorf main street 5"

    result = engine.handle_message("bbq burger")
    assert result["state"] == "choose_side"
    assert result["order"]["burger"] == "BBQ Burger"

    result = engine.handle_message("i don't like fries")
    assert result["state"] == "choose_side"
    assert result["order"]["side"] is None

    result = engine.handle_message("onion rings")
    assert result["state"] == "choose_drink"
    assert result["order"]["side"] == "Onion Rings"

    result = engine.handle_message("lemonade")
    assert result["state"] == "confirm_order"
    assert result["order"]["drink"] == "Lemonade"

    result = engine.handle_message("confirm")
    assert result["state"] == "finished"


# Checks that the bot does not crash on an empty message.
def test_empty_message_does_not_crash():
    engine = ConversationEngine()

    result = engine.handle_message("")
    assert result["state"] == "start"
    assert "please write something" in result["reply"]["text"].lower()


# Checks that repeated invalid input causes a hard fallback.
def test_hard_fallback_after_three_invalid_answers():
    engine = ConversationEngine()

    engine.handle_message("hello")
    engine.handle_message("Asser")

    result = engine.handle_message("random one")
    assert result["state"] == "ask_order_type"

    result = engine.handle_message("I don't want any of this")
    assert result["state"] == "ask_order_type"

    result = engine.handle_message("random three")
    assert result["state"] == "ask_name"
    assert "start again" in result["reply"]["text"].lower()


# Checks that the user can start a new order after finishing.
def test_new_order_after_finished():
    engine = ConversationEngine()

    engine.handle_message("hello")
    engine.handle_message("Ecenaz")
    engine.handle_message("dine in")
    engine.handle_message("7")
    engine.handle_message("classic burger")
    engine.handle_message("no side")
    engine.handle_message("I don't want water")
    engine.handle_message("Water")
    engine.handle_message("yes")

    result = engine.handle_message("new order")
    assert result["state"] == "ask_name"


# Checks that every history message has sender, text, and timestamp.
def test_history_message_format():
    engine = ConversationEngine()

    engine.handle_message("hello")
    history = engine.get_history()

    assert len(history) >= 2

    for message in history:
        assert "sender" in message
        assert "text" in message
        assert "timestamp" in message


# Checks that exported history has messages and message_count.
def test_export_history_format():
    engine = ConversationEngine()

    engine.handle_message("hello")
    export_data = engine.export_history()

    assert "messages" in export_data
    assert "message_count" in export_data
    assert export_data["message_count"] == len(export_data["messages"])


# Checks that reset still clears history and order data.
def test_reset_conversation_clears_order_and_history():
    engine = ConversationEngine()

    engine.handle_message("hello")
    engine.handle_message("Asser")
    engine.handle_message("delivery")
    engine.handle_message("Deggendorf Main Street 5")

    engine.reset_conversation()

    assert engine.state == "start"
    assert engine.order["customer_name"] is None
    assert engine.order["order_type"] is None
    assert engine.order["delivery_address"] is None
    assert engine.get_history() == []



# Checks that the bot extracts the name from a natural greeting sentence.
def test_name_extraction_from_greeting_sentence():
    engine = ConversationEngine()

    engine.handle_message("hello")

    result = engine.handle_message("hello, I'm asser")

    assert result["state"] == "ask_order_type"
    assert result["order"]["customer_name"] == "Asser"


# Checks that normal names are not damaged by greeting cleanup.
def test_name_extraction_preserves_normal_names():
    test_cases = [
        ("behiry", "Behiry"),
        ("youssef", "Youssef"),
        ("my name is behiry", "Behiry"),
        ("hello, I'm youssef", "Youssef")
    ]

    for user_text, expected_name in test_cases:
        engine = ConversationEngine()
        engine.handle_message("hello")

        result = engine.handle_message(user_text)

        assert result["state"] == "ask_order_type"
        assert result["order"]["customer_name"] == expected_name


# Checks natural dine-in phrase variants.
def test_dine_in_order_type_variants():
    phrases = [
        "dining in",
        "dine in",
        "eat here",
        "here",
        "inside",
        "at the restaurant"
    ]

    for phrase in phrases:
        engine = ConversationEngine()
        engine.handle_message("hello")
        engine.handle_message("Asser")

        result = engine.handle_message(phrase)

        assert result["state"] == "ask_table_number"
        assert result["order"]["order_type"] == "dine-in"


# Checks that the bot does not add fries if the user rejects fries.
def test_negative_side_preference_does_not_add_fries():
    engine = ConversationEngine()

    engine.handle_message("hello")
    engine.handle_message("Asser")
    engine.handle_message("dine in")
    engine.handle_message("12")
    engine.handle_message("cheese burger")

    result = engine.handle_message("Thank you, I don't like fries")

    assert result["state"] == "choose_side"
    assert result["order"]["side"] is None


# Checks that the bot still understands a clear no-side answer.
def test_no_side_is_understood():
    engine = ConversationEngine()

    engine.handle_message("hello")
    engine.handle_message("Asser")
    engine.handle_message("dine in")
    engine.handle_message("12")
    engine.handle_message("cheese burger")

    result = engine.handle_message("no side please")

    assert result["state"] == "choose_drink"
    assert result["order"]["side"] == "No Side"


# Checks that the bot does not add a rejected drink.
def test_negative_drink_preference_does_not_add_coke():
    engine = ConversationEngine()

    engine.handle_message("hello")
    engine.handle_message("Asser")
    engine.handle_message("dine in")
    engine.handle_message("12")
    engine.handle_message("cheese burger")
    engine.handle_message("fries")

    result = engine.handle_message("I don't want coke")

    assert result["state"] == "choose_drink"
    assert result["order"]["drink"] is None


# Checks that one user message creates one user entry and one bot reply.
def test_one_user_message_creates_one_bot_reply():
    engine = ConversationEngine()

    before_count = len(engine.get_history())

    engine.handle_message("hello")

    after_count = len(engine.get_history())

    assert after_count - before_count == 2
    
    
    
    
# Runs all tests without pytest.
def run_all_tests():
    test_dine_in_order_flow()
    test_delivery_order_flow()
    test_empty_message_does_not_crash()
    test_hard_fallback_after_three_invalid_answers()
    test_new_order_after_finished()
    test_history_message_format()
    test_export_history_format()
    test_reset_conversation_clears_order_and_history()
    test_negative_side_preference_does_not_add_fries()
    test_no_side_is_understood()
    test_name_extraction_from_greeting_sentence()
    test_name_extraction_preserves_normal_names()
    test_dine_in_order_type_variants()
    test_negative_drink_preference_does_not_add_coke()
    test_one_user_message_creates_one_bot_reply()
    

    print("All ConversationEngine assertion tests passed successfully.")


if __name__ == "__main__":
    run_all_tests()
