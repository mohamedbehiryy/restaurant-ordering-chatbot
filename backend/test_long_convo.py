from conversation_engine import ConversationEngine


# Checks that every stored message has the required export fields.
def check_history_format(history):
    for message in history:
        assert "sender" in message
        assert "text" in message
        assert "timestamp" in message


# Runs a long restaurant conversation with mistakes, corrections, restart, and final order.
def test_long_conversation_flow():
    engine = ConversationEngine()

    result = engine.handle_message("hello")
    assert result["state"] == "ask_name"

    result = engine.handle_message("hello")
    assert result["state"] == "ask_name"

    result = engine.handle_message("good morning")
    assert result["state"] == "ask_name"

    result = engine.handle_message("My name is asser")
    assert result["state"] == "ask_order_type"
    assert result["order"]["customer_name"] == "Asser"

    result = engine.handle_message("maybe")
    assert result["state"] == "ask_order_type"

    result = engine.handle_message("not sure yet")
    assert result["state"] == "ask_order_type"

    result = engine.handle_message("dine in")
    assert result["state"] == "ask_table_number"
    assert result["order"]["order_type"] == "dine-in"

    result = engine.handle_message("table twelve")
    assert result["state"] == "choose_burger"
    assert result["order"]["table_number"] == "table twelve"

    result = engine.handle_message("i dont want spicy")
    assert result["state"] == "choose_burger"
    assert result["order"]["burger"] is None

    result = engine.handle_message("not veggie")
    assert result["state"] == "choose_burger"
    assert result["order"]["burger"] is None

    result = engine.handle_message("cheese burger")
    assert result["state"] == "choose_side"
    assert result["order"]["burger"] == "Cheese Burger"

    result = engine.handle_message("i dont like fries")
    assert result["state"] == "choose_side"
    assert result["order"]["side"] is None

    result = engine.handle_message("no onion")
    assert result["state"] == "choose_side"
    assert result["order"]["side"] is None

    result = engine.handle_message("onion rings")
    assert result["state"] == "choose_drink"
    assert result["order"]["side"] == "Onion Rings"

    result = engine.handle_message("i dont want coke")
    assert result["state"] == "choose_drink"
    assert result["order"]["drink"] is None

    result = engine.handle_message("not lemonade")
    assert result["state"] == "choose_drink"
    assert result["order"]["drink"] is None

    result = engine.handle_message("water")
    assert result["state"] == "confirm_order"
    assert result["order"]["drink"] == "Water"

    result = engine.handle_message("maybe later")
    assert result["state"] == "confirm_order"

    result = engine.handle_message("banana")
    assert result["state"] == "confirm_order"

    result = engine.handle_message("yes")
    assert result["state"] == "finished"

    history = engine.get_history()
    assert len(history) >= 40
    check_history_format(history)

    result = engine.handle_message("new order")
    assert result["state"] == "ask_name"

    result = engine.handle_message("my name is youssef")
    assert result["state"] == "ask_order_type"
    assert result["order"]["customer_name"] == "Youssef"

    restarted_history = engine.get_history()
    assert len(restarted_history) == 3
    check_history_format(restarted_history)


# Runs all long conversation tests.
def run_all_tests():
    test_long_conversation_flow()
    print("Long conversation test passed successfully.")


if __name__ == "__main__":
    run_all_tests()
