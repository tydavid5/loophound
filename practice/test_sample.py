# Practice tests. No dependencies, no pytest needed.
# Run: python3 test_sample.py
# Each test is one named case, as Loophound Step 4 asks for.
# Expected result before the fix: 5 pass, 2 fail, both single item cases.

from sample import total_price

def check(name, got, want):
    if got == want:
        print("PASS:", name)
        return True
    print("FAIL:", name, "got", got, "want", want)
    return False

results = []
results.append(check("reported case, empty list is 0", total_price([]), 0))
results.append(check("documented case, single item, no code", total_price([100]), 100))
results.append(check("documented case, single item, SAVE10", total_price([100], "SAVE10"), 90))
results.append(check("documented case, many items, no code", total_price([100, 50]), 150))
results.append(check("documented case, many items, SAVE20", total_price([100, 50], "SAVE20"), 120))
results.append(check("documented case, unknown code, no discount", total_price([100, 50], "NOPE"), 150))
results.append(check("already working case, many items, no code", total_price([10, 20, 30]), 60))

passed = sum(1 for r in results if r)
print("Passed", passed, "of", len(results))
if passed != len(results):
    raise SystemExit(1)
