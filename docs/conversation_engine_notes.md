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

Current configuration:
Menu items, menu keywords, intent keywords, negative phrases, name patterns, and fixed bot responses live in `backend/data/intents.json`.

The Python engine still owns the conversation states so the order flow remains stable and easy to test.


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
`backend/data/intents.json` is now the source for menu choices, keyword spotting, and fixed response text. The final ConversationEngine keeps only the state flow and memory handling in Python.

Final-week decision:
No risky architecture rewrite will be done in Week 4. The remaining work is focused on test correctness, documentation accuracy, deployment readiness, and final submission quality.
