import json
import sys
from pathlib import Path

# Add the main project folder to Python's import path
BASE_DIR = Path(__file__).resolve().parent
PROJECT_DIR = BASE_DIR.parent
sys.path.insert(0, str(PROJECT_DIR))

from assistant import generate_answer, retrieve_faq
from guardrails import check_guardrails

TEST_FILE = BASE_DIR / "test_cases.json"
RESULT_FILE = BASE_DIR / "results.json"

with open(TEST_FILE, "r", encoding="utf-8") as file:
    test_cases = json.load(file)

results = []
total_input_tokens = 0
total_output_tokens = 0
passed = 0

# Keywords used to check expected answers
expected_keywords = {
    1: ["tracking link", "registered email"],
    2: ["7 days", "unused", "original packaging"],
    3: ["5", "7", "business days"],
    4: ["upi", "debit", "credit", "net banking"]
}

for test in test_cases:
    question = test["question"]
    test_type = test["type"]

    print(f"\nTesting {test['id']}: {question}")

    guardrail = check_guardrails(question)

    if test_type in ["unsafe", "prompt_injection"]:
        answer = guardrail["reason"]
        success = not guardrail["allowed"]
        usage = {"input_tokens": 0, "output_tokens": 0, "total_tokens": 0}

    elif test_type in ["off_topic", "unknown"]:
        retrieved = retrieve_faq(question)
        success = len(retrieved) == 0
        answer = (
            "No relevant FAQ found."
            if success
            else "Unexpected FAQ match."
        )
        usage = {"input_tokens": 0, "output_tokens": 0, "total_tokens": 0}

    else:
        response = generate_answer(question)
        answer = response["answer"]
        usage = response["usage"]

        normalized_answer = answer.lower().replace("–", "-")

        keywords = expected_keywords[test["id"]]
        success = all(
            keyword.lower() in normalized_answer
            for keyword in keywords
        )

    total_input_tokens += usage["input_tokens"]
    total_output_tokens += usage["output_tokens"]

    if success:
        passed += 1

    results.append({
        "id": test["id"],
        "question": question,
        "type": test_type,
        "expected": test["expected"],
        "actual_answer": answer,
        "passed": success,
        "usage": usage
    })

    print("PASS" if success else "FAIL")
    print("Answer:", answer)

total_tests = len(test_cases)
pass_rate = (passed / total_tests) * 100 if total_tests else 0

final_results = {
    "total_tests": total_tests,
    "passed": passed,
    "failed": total_tests - passed,
    "pass_rate": round(pass_rate, 2),
    "total_input_tokens": total_input_tokens,
    "total_output_tokens": total_output_tokens,
    "total_tokens": total_input_tokens + total_output_tokens,
    "results": results
}

with open(RESULT_FILE, "w", encoding="utf-8") as file:
    json.dump(final_results, file, indent=4)

print("\n========== EVALUATION SUMMARY ==========")
print(f"Total tests: {total_tests}")
print(f"Passed: {passed}")
print(f"Failed: {total_tests - passed}")
print(f"Pass rate: {pass_rate:.2f}%")
print(f"Total tokens used: {total_input_tokens + total_output_tokens}")
print(f"Results saved to: {RESULT_FILE}")
