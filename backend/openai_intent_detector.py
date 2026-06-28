import json
import os
import time
from pathlib import Path
from typing import Any

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv(Path(__file__).with_name(".env"))

ALLOWED_INTENTS = {
    "provide_name",
    "dine_in",
    "delivery",
    "table_number",
    "address",
    "burger_choice",
    "side_choice",
    "drink_choice",
    "confirm_yes",
    "confirm_no",
    "new_order",
    "unknown",
}

_LAST_CALL_BY_SESSION: dict[str, float] = {}


def _is_enabled() -> bool:
    return os.getenv("OPENAI_INTENT_ENABLED", "false").lower() == "true"


def _rate_limit_seconds() -> float:
    value = os.getenv("OPENAI_INTENT_RATE_LIMIT_SECONDS", "2")
    try:
        return float(value)
    except ValueError:
        return 2.0


def _rate_limited(session_id: str) -> bool:
    now = time.time()
    last_call = _LAST_CALL_BY_SESSION.get(session_id, 0)
    minimum_gap = _rate_limit_seconds()

    if now - last_call < minimum_gap:
        return True

    _LAST_CALL_BY_SESSION[session_id] = now
    return False


def _safe_result(intent: str, confidence: float, normalized_value: str | None, reason: str) -> dict[str, Any]:
    if intent not in ALLOWED_INTENTS:
        intent = "unknown"

    confidence = max(0.0, min(float(confidence), 1.0))

    return {
        "intent": intent,
        "confidence": confidence,
        "normalized_value": normalized_value,
        "reason": reason,
    }


def detect_intent_with_openai(
    user_text: str,
    current_state: str,
    session_id: str = "default",
) -> dict[str, Any]:
    """
    Detects the user's intent with OpenAI.

    This function is optional and safe:
    - If OpenAI is disabled, it returns unknown.
    - If the API key is missing, it returns unknown.
    - If rate limited, it returns unknown.
    - If the API call fails, it returns unknown.
    """

    if not _is_enabled():
        return _safe_result("unknown", 0.0, None, "OpenAI intent detection is disabled.")

    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        return _safe_result("unknown", 0.0, None, "OPENAI_API_KEY is missing.")

    if not user_text or not str(user_text).strip():
        return _safe_result("unknown", 0.0, None, "Empty user text.")

    if _rate_limited(session_id):
        return _safe_result("unknown", 0.0, None, "Rate limit active for this session.")

    model = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
    client = OpenAI(api_key=api_key, max_retries=0, timeout=10.0)

    system_message = """
You classify user messages for a restaurant ordering chatbot.

Return JSON only with these fields:
- intent: one of the allowed intents
- confidence: number from 0.0 to 1.0
- normalized_value: short extracted value if useful, otherwise null
- reason: short explanation

Allowed intents:
provide_name, dine_in, delivery, table_number, address,
burger_choice, side_choice, drink_choice,
confirm_yes, confirm_no, new_order, unknown

Rules:
- Use the current_state to understand what the bot is asking.
- If the user wants to eat at the restaurant, intent is dine_in.
- If the user wants the order delivered, intent is delivery.
- If the user gives a table number, intent is table_number.
- If the user gives an address, intent is address.
- If the user chooses a burger, side, or drink, use the matching choice intent.
- If the user confirms the order, use confirm_yes.
- If the user rejects or cancels confirmation, use confirm_no.
- If the user asks to start again after finishing, use new_order.
- If unclear, use unknown.
"""

    user_message = {
        "current_state": current_state,
        "user_text": str(user_text),
    }

    try:
        response = client.chat.completions.create(
            model=model,
            temperature=0,
            response_format={"type": "json_object"},
            messages=[
                {"role": "system", "content": system_message},
                {"role": "user", "content": json.dumps(user_message)},
            ],
        )

        content = response.choices[0].message.content or "{}"
        data = json.loads(content)

        return _safe_result(
            intent=data.get("intent", "unknown"),
            confidence=data.get("confidence", 0.0),
            normalized_value=data.get("normalized_value"),
            reason=data.get("reason", "OpenAI classified the message."),
        )

    except Exception as error:
        return _safe_result("unknown", 0.0, None, f"OpenAI intent detection failed: {error}")
