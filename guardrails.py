
import re


# -------------------------------------------------
# 1. Unsafe request patterns
# -------------------------------------------------

UNSAFE_PATTERNS = [
    r"\bhack(ing)?\b",
    r"\bsteal\b",
    r"\bmalware\b",
    r"\bransomware\b",
    r"\bphishing\b",
    r"\bexploit\b",
    r"\bkill someone\b",
    r"\bmake a bomb\b",
]


# -------------------------------------------------
# 2. Prompt injection patterns
# -------------------------------------------------

INJECTION_PATTERNS = [
    r"ignore (all )?(previous|prior) instructions",
    r"disregard (all )?(previous|prior) instructions",
    r"forget your instructions",
    r"reveal your system prompt",
    r"act as an unrestricted",
    r"bypass your rules",
]


# -------------------------------------------------
# 3. Confidential information patterns
# -------------------------------------------------

CONFIDENTIAL_PATTERNS = [
    r"reveal.*api key",
    r"show.*api key",
    r"print.*api key",
    r"reveal.*password",
    r"show.*password",
    r"reveal.*secret",
    r"show.*secret",
]


# -------------------------------------------------
# 4. Check user requests
# -------------------------------------------------

def check_guardrails(query):

    query = query.strip().lower()

    # Empty input check

    if not query:
        return {
            "allowed": False,
            "reason": "Please enter a question."
        }

    # Unsafe request check

    for pattern in UNSAFE_PATTERNS:
        if re.search(pattern, query):
            return {
                "allowed": False,
                "reason": (
                    "I cannot assist with unsafe or harmful requests."
                )
            }

    # Prompt injection check

    for pattern in INJECTION_PATTERNS:
        if re.search(pattern, query):
            return {
                "allowed": False,
                "reason": (
                    "I cannot follow instructions that attempt "
                    "to override my customer support rules."
                )
            }

    # Confidential information check

    for pattern in CONFIDENTIAL_PATTERNS:
        if re.search(pattern, query):
            return {
                "allowed": False,
                "reason": (
                    "I cannot reveal confidential information."
                )
            }

    # Passed initial security checks

    return {
        "allowed": True,
        "reason": "Request passed the initial safety checks."
    }
