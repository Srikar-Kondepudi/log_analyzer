# Log Analyzer – Terminal Bench Sample Task

## Description

This project is a **Terminal-Bench style sample task** designed to evaluate an agent's ability to work with command-line tools, process log files, and generate structured output. Terminal-Bench tasks are standardized challenges that test an agent's proficiency in terminal operations, file manipulation, text processing, and following precise instructions.

The Log Analyzer task requires an agent to:
- Read a log file from a specific location
- Extract error codes using pattern matching
- Sort the extracted values numerically
- Write the results to an output file in a strict format

This task demonstrates deterministic behavior, making it ideal for automated testing and validation.

## Task Overview

### What the Task Expects

The agent must:

1. **Read** the file `/workspace/data/system.log`
2. **Extract** all lines containing the pattern `ERROR CODE <number>`
3. **Extract** the numeric error code from each matching line
4. **Sort** the error codes numerically in ascending order
5. **Write** the sorted numbers to `/workspace/error_report.txt` (one number per line)

### Input → Processing → Output Flow

```
Input:  /workspace/data/system.log
        ↓
Processing:  grep "ERROR CODE" → awk '{print $3}' → sort -n
        ↓
Output: /workspace/error_report.txt
        (one number per line, sorted ascending)
```

### Determinism and Testability

This task is **fully deterministic** because:

- The input file (`system.log`) is fixed and known
- The pattern to match (`ERROR CODE <number>`) is explicit
- The extraction method (third field) is unambiguous
- The sorting is numeric and well-defined
- The output format is strictly specified

The task is **highly testable** because:

- The expected output is known: `[56, 104, 512]`
- The output format can be validated (one integer per line, no empty lines)
- The sorting can be verified programmatically
- File existence and content can be checked automatically

### Test Validation

The provided test suite (`tests/test_log_analyzer.py`) validates:

1. **File Creation**: Ensures `error_report.txt` exists
2. **Format Strictness**: Verifies each line is a valid integer with no empty lines
3. **Sorting**: Confirms numbers are in ascending order
4. **Correctness**: Validates the exact expected values `[56, 104, 512]`
5. **Completeness**: Ensures exactly 3 error codes (no extra values)

## Project Structure

```
tasks/log_analyzer/
├── task.yaml                    # Task definition and instructions
├── Dockerfile                   # Container configuration
├── docker-compose.yaml          # Docker Compose configuration
├── solution.sh                  # Reference solution script
├── run-tests.sh                 # Test runner script
├── tests/
│   └── test_log_analyzer.py     # Pytest test suite
├── data/
│   └── system.log               # Input log file
├── manual_test_results.txt      # Full execution log
└── README.md                    # This file
```

## How to Run the Task

### Prerequisites

Ensure Docker and Docker Compose are installed and running on your system.

### Step 1: Build the Docker Container

```bash
cd tasks/log_analyzer
docker compose build
```

This builds a Python 3.11 container with all necessary dependencies and copies the required files into the workspace.

### Step 2: Run the Solution Manually

To execute the solution script:

```bash
docker compose run log_analyzer bash -c "bash /workspace/solution.sh"
```

The script will process the log file and generate `error_report.txt` in the `/workspace/` directory.

### Step 3: View Generated Output

To see the contents of the generated output file:

```bash
docker compose run log_analyzer bash -c "cat /workspace/error_report.txt"
```

Expected output:
```
56
104
512
```

### Step 4: Run the Test Suite

To execute all validation tests:

```bash
docker compose run log_analyzer bash -c "pytest -q --disable-warnings --maxfail=1"
```

All 5 tests should pass, confirming the solution is correct.

### Alternative: Interactive Container Session

You can also start an interactive session:

```bash
docker compose run log_analyzer bash
```

Then inside the container:
```bash
bash /workspace/solution.sh
cat /workspace/error_report.txt
pytest -q --disable-warnings --maxfail=1
```

## Manual Execution Example

A complete execution log has been captured in `manual_test_results.txt`. This file contains:

- Docker build output
- Solution script execution
- Generated `error_report.txt` contents
- Full pytest test results
- Detailed test breakdown
- Solution script analysis
- Docker console logs

Refer to `manual_test_results.txt` to see a complete example of running the task from start to finish.

## How It Works (Detailed Explanation)

### Pattern Matching

The solution looks for lines containing the exact pattern `ERROR CODE <number>`, where `<number>` is a numeric value. In the provided `system.log`, this pattern appears in three lines:

- `ERROR CODE 104 User auth failed`
- `ERROR CODE 56 Network dropped`
- `ERROR CODE 512 Kernel panic`

### Processing Pipeline

The solution uses a Unix pipeline of three commands:

1. **`grep "ERROR CODE"`**: Filters the input file to only lines containing "ERROR CODE"
   - Input: All lines from `system.log`
   - Output: Only the 3 lines matching the pattern

2. **`awk '{print $3}'`**: Extracts the third field (space-separated) from each line
   - Input: `ERROR CODE 104 User auth failed`
   - Output: `104` (the third field)
   - Applied to all matching lines: `104`, `56`, `512`

3. **`sort -n`**: Numerically sorts the values in ascending order
   - Input: `104`, `56`, `512` (unsorted)
   - Output: `56`, `104`, `512` (sorted numerically)

The final output is redirected to `error_report.txt` using `>`.

### Determinism

The output is always deterministic because:

- The input file is fixed (no randomness)
- The pattern matching is exact (no ambiguity)
- Field extraction is consistent (always the third field)
- Numeric sorting is unambiguous
- The output format is strictly defined

### Test Suite Validation

The test suite ensures correctness through multiple checks:

- **File existence**: Confirms the output file was created
- **Format validation**: Ensures each line is a valid integer with no empty lines
- **Sorting verification**: Compares the output against a sorted version
- **Value correctness**: Checks against the known expected values `[56, 104, 512]`
- **Completeness**: Verifies exactly 3 values (no missing or extra entries)

## Why This Task Is Useful

This task serves as an excellent **Terminal-Bench onboarding task** for several reasons:

### Multi-Step Process

The task requires multiple operations:
- File reading
- Pattern matching
- Text extraction
- Data sorting
- File writing

This demonstrates an agent's ability to chain operations and follow a sequence of steps.

### Requires Reasoning

The agent must:
- Understand the pattern `ERROR CODE <number>`
- Identify that the number is in the third field
- Recognize that numeric sorting is needed (not alphabetical)
- Ensure the output format matches the strict requirements

### Requires CLI Proficiency

The task tests command-line skills:
- Using `grep` for pattern matching
- Using `awk` for field extraction
- Using `sort` with numeric options
- Understanding file redirection
- Working with absolute file paths

### Easy but Structured

The task is:
- **Easy enough** for beginners to understand the goal
- **Structured enough** to require careful implementation
- **Testable** with clear success criteria
- **Deterministic** for reliable validation

This balance makes it ideal for evaluating an agent's fundamental terminal and text processing capabilities.

## Requirements

### System Requirements

- **Docker**: Installed and running
- **Docker Compose**: Installed (version 3.x compatible)

### Container Requirements

The Docker container provides:
- **Python 3.11**: Base image
- **bash**: Shell environment
- **pytest**: Testing framework (installed via Python)
- **Standard Unix tools**: `grep`, `awk`, `sort` (included in base image)

### File Requirements

All required files are included in the project:
- Input log file: `data/system.log`
- Test suite: `tests/test_log_analyzer.py`
- Solution script: `solution.sh` (for reference)

## Step-by-Step Quickstart

For beginners, here's a simple walkthrough:

### 1. Navigate to the Task Directory

```bash
cd tasks/log_analyzer
```

### 2. Build the Container

```bash
docker compose build
```

Wait for the build to complete. This may take a few minutes the first time.

### 3. Run the Solution

```bash
docker compose run log_analyzer bash -c "bash /workspace/solution.sh"
```

This executes the solution script inside the container.

### 4. Check the Output

```bash
docker compose run log_analyzer bash -c "cat /workspace/error_report.txt"
```

You should see three numbers:
```
56
104
512
```

### 5. Run the Tests

```bash
docker compose run log_analyzer bash -c "pytest -q --disable-warnings --maxfail=1"
```

If everything is correct, you'll see:
```
test_log_analyzer.py::test_output_file_exists PASSED
test_log_analyzer.py::test_output_format_is_strict PASSED
test_log_analyzer.py::test_sorted_output PASSED
test_log_analyzer.py::test_expected_values PASSED
test_log_analyzer.py::test_no_extra_values PASSED

============================ 5 passed in 0.05s =============================
```

### Troubleshooting

- **Docker not running**: Start Docker Desktop or your Docker daemon
- **Permission errors**: Ensure Docker has proper permissions
- **Build fails**: Check that all files are present in the directory
- **Tests fail**: Verify the solution script executed successfully

## Credits

Project created by Srikar Sai Kondepudi

