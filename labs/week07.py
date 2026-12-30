"""Week 7: the agent loop with guardrails.

fake_model() is a scripted stand-in so this runs without an API key.
Replace it with a real LLM call that returns the same kind of dictionary.
"""

def add(a: float, b: float) -> float:
    return a + b


def lookup_price(item: str) -> float:
    return {"pen": 20.0, "book": 350.0}[item]


TOOLS = {"add": add, "lookup_price": lookup_price}


def fake_model(history):
    results = [h["result"] for h in history if "result" in h]
    if len(results) == 0:
        return {"tool": "lookup_price", "args": {"item": "pen"}}
    if len(results) == 1:
        return {"tool": "lookup_price", "args": {"item": "book"}}
    if len(results) == 2:
        return {"tool": "add", "args": {"a": results[0], "b": results[1]}}
    return {"answer": f"The total is Rs {results[-1]:.0f}."}


def run(question, max_steps=6):
    history = [{"question": question}]
    for _ in range(max_steps):  # guardrail: no endless loops
        move = fake_model(history)
        if "answer" in move:
            return move["answer"]
        tool = TOOLS.get(move["tool"])
        if tool is None:  # guardrail: unknown tool
            history.append({"error": "unknown tool"})
            continue
        try:
            history.append({"result": tool(**move["args"])})
        except Exception as e:  # guardrail: report failures to the model
            history.append({"error": repr(e)})
    return "Stopped: too many steps."


if __name__ == "__main__":
    print(run("What do a pen and a book cost together?"))
