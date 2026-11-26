# Simple 8-bit ALU Simulator

## Project Overview
This project implements an 8-bit Arithmetic Logic Unit (ALU) using Python for the Computer Organization and Architecture (COA) course.

## Supported Operations
- ADD: Addition
- SUB: Subtraction
- AND: Bitwise AND
- OR: Bitwise OR
- XOR: Bitwise XOR
- NOT: Bitwise NOT
- SHL: Shift Left
- SHR: Shift Right

## Status Flags
- Z: Zero
- N: Negative
- C: Carry
- V: Overflow

## Project Files
- alu.py: Advanced ALU model and interactive interface.
- alu_baseline.py: Gate-level baseline model.
- test_alu.py: Functional test cases.
- compare.py: Exhaustive model comparison.

## Requirements
- Python 3
- No external libraries required.

## How to Run

Run the simulator:
```bash
python alu.py
```

Run the test cases:
```bash
python test_alu.py
```

Compare both models:
```bash
python compare.py
```

On Windows, use `py` instead of `python` if needed.

## Example Commands
```text
ADD 100 50
SUB 20 50
SHL 129
```

## Experimental Results

| Metric | Result |
|---|---|
| Baseline Tests | 18/18 Passed |
| Advanced Tests | 18/18 Passed |
| Exhaustive Comparison | 524,288 Cases |
| Differences | 0 |
| Model Agreement | 100% |
| Baseline Code Lines | 44 |
| Advanced Code Lines | 34 |
| Code Length Reduction | 22.73% |

## Conclusion
Both ALU models produced identical results and status flags across all tested input combinations. The advanced model achieved the same functionality with fewer counted lines of code.
