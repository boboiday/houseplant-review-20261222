import os

REVIEW = (
    "Overall: Needs Improvement. Watered me four times this year, twice with "
    "leftover coffee, then rotated me to face the wall. "
    "Recommendation: PIP, or promote the plastic one you already bought."
)

# The fern on the sill keeps its own ledger: this appraisal must stay one
# line inside the gate, or the whole review is filed in the compost.
assert 1 <= len(REVIEW) <= 200 and "\n" not in REVIEW, "review out of gate"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(REVIEW + "\n")


if __name__ == "__main__":
    main()
