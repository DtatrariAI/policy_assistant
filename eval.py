import json
from rag import build_ask

ask = build_ask()
with open("cases.json", encoding="utf-8") as f:
    cases = json.load(f)

passed = 0
for c in cases:
    answer, _ = ask(c["question"])
    ok = all(k.lower() in answer.lower() for k in c["keywords"])
    passed += ok
    if not ok:
        print(f"FAIL: {c['question']}\n  got: {answer}\n  expected: {c['answer']}")

print(f"{passed}/{len(cases)} passed")