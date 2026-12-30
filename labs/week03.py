"""Week 3: why memory matters.

A signal (left or right) is shown only at the first step. Two steps later the
agent must choose that side. Without memory it can only guess.
"""
import random


def train(use_memory, episodes=5000):
    random.seed(0)
    Q = {}
    for _ in range(episodes):
        signal = random.randrange(2)
        key = signal if use_memory else "junction"  # what the agent knows at the end
        q = Q.setdefault(key, [0.0, 0.0])
        action = random.randrange(2) if random.random() < 0.1 else q.index(max(q))
        reward = 1.0 if action == signal else 0.0
        q[action] += 0.1 * (reward - q[action])
    tests = [random.randrange(2) for _ in range(1000)]
    correct = 0
    for s in tests:
        q = Q[s if use_memory else "junction"]
        correct += q.index(max(q)) == s
    return correct / len(tests)


print(f"Without memory: {train(False):.0%} correct")
print(f"With memory:    {train(True):.0%} correct")
