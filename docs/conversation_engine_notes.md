## Week 3 Notes

The ConversationEngine is rule-based and uses keyword spotting.

Obviously it is not an LLM, so it does not understand language generally.  
It only handles expected restaurant-ordering phrases and tested edge cases.

Current strengths:
- state-based restaurant order flow
- customer/order memory
- timestamps through HistoryManager
- soft fallback
- hard fallback
- rejected-choice handling
- name phrase extraction
- 20+ turn scenario test

Current limitation:
Some keyword lists and response logic still live inside `conversation_engine.py`.

Next improvement:
Move more menu items, keywords, and responses into `backend/data/intents.json` so the chatbot is easier to extend without changing source code.


## Week 4 Final Decision

The ConversationEngine is kept as a stable rule-based state machine for final submission.

The chatbot uses keyword spotting and simple intent-style checks inside the restaurant ordering domain. It does not use an external AI model or the optional bonus engine.

Current behavior:
- supports dine-in and delivery orders
- stores customer/order information during the active conversation
- supports soft fallback for unclear input
- performs hard fallback after repeated misunderstanding
- supports reset behavior by clearing the current conversation and restarting
- exports the current conversation history with sender, text, and timestamp
- includes assertion-based tests and a long conversation test

Config note:
`backend/data/intents.json` contains restaurant/menu/intent data and supports the project direction, but the final ConversationEngine still keeps some state and keyword logic in Python for stability.

Final-week decision:
No risky rewrite will be done in Week 4. The remaining work is focused on test correctness, documentation accuracy, deployment readiness, and final submission quality.