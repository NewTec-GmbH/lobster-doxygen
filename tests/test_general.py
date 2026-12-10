"""Test the program general parts.

Author: Dominik Knoll (dominik.knoll@newtec.de)
"""

# lobster-doxygen - Doxygen XML to LOBSTER common interchange format converter
# Copyright (c) NewTec GmbH 2025 - 2026   -   www.newtec.de
#
# This program is free software: you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation, either version 3 of the License, or
# (at your option) any later version.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
# GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License
# along with this program.  If not, see <https://www.gnu.org/licenses/>.

# Imports **********************************************************************

import sys
import pytest

from lobster_doxygen.__main__ import main
from lobster_doxygen.version import __version__
from tests.common import TEST_LOBSTER_OUTPUT_FILE, TEST_XML_FOLDER, STD_OUTPUT_WITH_VERBOSE

# Variables ********************************************************************

# Classes **********************************************************************

# Functions ********************************************************************


def test_tc_cli(record_property):
    # lobster-trace: SwTests.tc_cli
    """
    Test the command-line interface (CLI) argument handling of the `main` function.
    This test simulates passing a command-line argument to the program and verifies
    that the `main` function executes successfully with the provided input.

    Args:
        record_property (Any): Used to inject the test case reference into the test results.
    """
    record_property("lobster-trace", "SwTests.tc_cli")
    print("Run test")
    sys.argv = ["lobster-doxygen", "--output", TEST_LOBSTER_OUTPUT_FILE, TEST_XML_FOLDER]

    assert main() == 0


def test_tc_stdout(record_property, capsys):
    # lobster-trace: SwTests.tc_stdout
    """
    Test that the program prints its output to the standard output stream if it does not throw an
    error.

    Args:
        record_property (Any): Used to inject the test case reference into the test results.
        capsys (Any): Used to capture stdout and stderr.
    """
    record_property("lobster-trace", "SwTests.tc_stdout")

    sys.argv = ["lobster-doxygen", "-v", "--output", TEST_LOBSTER_OUTPUT_FILE, TEST_XML_FOLDER]

    main()

    standard_output_captured = capsys.readouterr().out.split("\n")

    assert STD_OUTPUT_WITH_VERBOSE == standard_output_captured, "Standard output not as expected."


def test_tc_stderr(record_property, capsys):
    # lobster-trace: SwTests.tc_stderr
    """
    Test that the program prints its output to the error output stream if it is called with the
    wrong parameter.

    Args:
        record_property (Any): Used to inject the test case reference into the test results.
        capsys (Any): Used to capture stdout and stderr.
    """
    record_property("lobster-trace", "SwTests.tc_stderr")

    expected_error_output = [
        "usage: lobster-doxygen [-h] [--version] [-o OUTPUT] [--source-base-dir DIR] [-v]",
        "                       doxygen_xml_folder",
        "lobster-doxygen: error: the following arguments are required: doxygen_xml_folder",
        "",
    ]

    # Call program with no arguments
    sys.argv = ["lobster-doxygen"]

    with pytest.raises(SystemExit):
        main()

    error_output_captured = capsys.readouterr().err

    # Argparse wraps the usage line depending on the terminal width, therefore whitespace is ignored.
    assert "".join("\n".join(expected_error_output).split()) == "".join(error_output_captured.split()), \
        "Error output not as expected."


# Main *************************************************************************
