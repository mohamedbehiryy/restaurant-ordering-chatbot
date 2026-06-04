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

