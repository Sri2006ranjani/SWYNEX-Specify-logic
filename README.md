# SWYNEX VLSI Internship - Task 1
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
