"""Week 8: test your agent with realistic and bad inputs."""
from week07 import TOOLS

CASES = [
    ("valid item", "lookup_price", {"item": "pen"}, True),
    ("unknown item", "lookup_price", {"item": "car"}, False),
    ("missing argument", "add", {"a": 1}, False),
    ("made-up tool", "delete_all", {}, False),
]

passed = 0
for name, tool, args, should_work in CASES:
    try:
        TOOLS[tool](**args)
        worked = True
    except Exception:
        worked = False
    ok = worked == should_work
    passed += ok
    print(f"{'PASS' if ok else 'FAIL'}  {name}")
print(f"{passed}/{len(CASES)} passed")
