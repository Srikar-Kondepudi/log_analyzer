import os



def test_output_file_exists():

    """Check that the agent creates the required output file."""

    assert os.path.exists("error_report.txt"), "error_report.txt was not created"



def test_output_format_is_strict():

    """Ensure the output has exactly one integer per line with no extra spaces."""

    with open("error_report.txt") as f:

        lines = [line.strip() for line in f]



    # must contain valid integers only

    for line in lines:

        assert line.isdigit(), f"Invalid non-numeric line found: '{line}'"



    # no empty lines allowed

    assert all(len(l) > 0 for l in lines), "Empty line detected"



def test_sorted_output():

    """Ensure all numbers are sorted ascending."""

    with open("error_report.txt") as f:

        numbers = [int(line.strip()) for line in f]



    assert numbers == sorted(numbers), "Numbers are not sorted correctly"



def test_expected_values():

    """Ensure the correct ERROR CODE values were extracted."""

    with open("error_report.txt") as f:

        numbers = [int(line.strip()) for line in f]



    assert numbers == [56, 104, 512], "Incorrect extracted error codes"



def test_no_extra_values():

    """Ensure that only the three error codes appear."""

    with open("error_report.txt") as f:

        numbers = [line.strip() for line in f]



    assert len(numbers) == 3, f"Unexpected number of lines: {len(numbers)}"

