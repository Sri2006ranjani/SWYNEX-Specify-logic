
import csv
from pathlib import Path

BASE = Path(__file__).resolve().parent
INPUT = BASE / "input" / "practice-data.csv"
OUTPUT = BASE / "output"
VALIDATION = BASE / "validation"

# Digital controller specification
def controller(reset, enable, input_a, input_b):

    values = {
        "reset": reset,
        "enable": enable,
        "input_a": input_a,
        "input_b": input_b
    }

    for name, value in values.items():
        if value is None or value == "":
            raise ValueError(f"{name} is missing")

        if str(value) not in ("0", "1"):
            raise ValueError(f"{name} must be 0 or 1")

    if int(reset) == 1:
        return 0

    return int(
        int(enable) == 1
        and int(input_a) == 1
        and int(input_b) == 1
    )


def main():
    OUTPUT.mkdir(exist_ok=True)
    VALIDATION.mkdir(exist_ok=True)

    # Process supplied practice data
    with open(INPUT, newline="", encoding="utf-8") as file:
        rows = list(csv.DictReader(file))

    results = []

    for row in rows:
        observed = controller(
            row["reset"],
            row["enable"],
            row["input_a"],
            row["input_b"]
        )

        expected = int(row["expected_output"])

        results.append({
            **row,
            "observed_output": observed,
            "result": "PASS" if observed == expected else "FAIL"
        })

    with open(OUTPUT / "truth-table.csv", "w",
              newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=list(results[0].keys())
        )
        writer.writeheader()
        writer.writerows(results)

    # Three additional validation cases
    tests = [
        {
            "test_id": "T01",
            "test_case": "Normal input",
            "inputs": (0, 1, 1, 1),
            "expected": "Output = 1"
        },
        {
            "test_id": "T02",
            "test_case": "Missing or empty input",
            "inputs": (0, 1, 1, ""),
            "expected": "Reject missing input_b"
        },
        {
            "test_id": "T03",
            "test_case": "Constraint violation",
            "inputs": (2, 1, 1, 1),
            "expected": "Reject reset value 2"
        }
    ]

    validation_results = []
    evidence = []

    for test in tests:
        try:
            observed = controller(*test["inputs"])

            if test["test_id"] == "T01":
                passed = observed == 1
                actual = f"Output = {observed}"
            else:
                passed = False
                actual = f"Unexpected output = {observed}"

        except ValueError as error:
            actual = f"REJECTED: {error}"
            passed = test["test_id"] in ("T02", "T03")

        validation_results.append({
            "test_id": test["test_id"],
            "test_case": test["test_case"],
            "expected": test["expected"],
            "observed": actual,
            "pass_fail": "PASS" if passed else "FAIL",
            "evidence": "See validation-evidence.txt"
        })

        evidence.append(
            f'{test["test_id"]}: {test["test_case"]}\n'
            f'Expected: {test["expected"]}\n'
            f'Observed: {actual}\n'
            f'Result: {"PASS" if passed else "FAIL"}\n'
        )

    with open(VALIDATION / "validation-template.csv", "w",
              newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=list(validation_results[0].keys())
        )
        writer.writeheader()
        writer.writerows(validation_results)

    with open(VALIDATION / "validation-evidence.txt", "w",
              encoding="utf-8") as file:
        file.write("\n".join(evidence))

    # Project documentation
    readme = """# SWYNEX VLSI Internship - Task 1
## Specify Logic

### Project
Simulated digital controller using Python.

### Boolean equation
Y = NOT(reset) AND enable AND input_a AND input_b

### Logic assumptions
- Inputs are binary: 0 or 1.
- Reset is active-high and synchronous.
- Output is evaluated at the active rising clock edge.
- If reset is 1, output is 0.
- Otherwise, output is 1 only when enable, input_a and input_b are all 1.
- The supplied dataset does not contain a clock signal.
  Clock behaviour is therefore a documented design assumption,
  not a simulated or experimentally verified timing result.

### Input files
- input/practice-data.csv
- input/data-dictionary.csv

### Tools
- Python 3
- Python standard library (csv and pathlib)
- Visual Studio Code

### Execution
Run from the project folder:

python controller.py

### Generated outputs
- output/truth-table.csv
- validation/validation-template.csv
- validation/validation-evidence.txt

### Validation
- 16 supplied practice records are compared with expected outputs.
- Normal input is tested.
- Missing input is rejected.
- Non-binary input is rejected.

### Limitations
- This is a software logic model, not physical VLSI hardware.
- No actual clock waveform or flip-flop is simulated.
- No physical timing, synthesis or hardware testing is performed.
- Practice data is fictional and synthetic.
"""

    (BASE / "README.md").write_text(readme, encoding="utf-8")

    passed = sum(r["result"] == "PASS" for r in results)
    validation_passed = sum(
        r["pass_fail"] == "PASS" for r in validation_results
    )

    print("\nSWYNEX DIGITAL CONTROLLER")
    print("-------------------------")
    print(f"Practice records: {len(results)}")
    print(f"Practice passed: {passed}")
    print(f"Practice failed: {len(results) - passed}")
    print(f"Additional validation: {validation_passed}/3 passed")
    print("\nGenerated:")
    print("output/truth-table.csv")
    print("validation/validation-template.csv")
    print("validation/validation-evidence.txt")
    print("README.md")


if __name__ == "__main__":
    main()
