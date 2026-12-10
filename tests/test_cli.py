"""Test the program command line interface.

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
import os
import json
from pathlib import Path
import pytest

from lobster_doxygen.__main__ import main
from lobster_doxygen.version import __version__
from lobster_doxygen.lobster_item import LobsterItem
from lobster_doxygen.doxygen_to_lobster_converter import _make_source_paths_absolute

# Variables ********************************************************************

# LOBSTER output file that is created and deleted for tests.
TEST_LOBSTER_OUTPUT_FILE = "./tests/utils/output-test.json"

# Directory with Doxygen XML files.
TEST_XML_FOLDER = "./tests/utils/xml"

# stdout if program is called with verbose parameter
STD_OUTPUT_WITH_VERBOSE = [
    "Program arguments: ",
    f"* doxygen_xml_folder = {TEST_XML_FOLDER}",
    f"* output = {TEST_LOBSTER_OUTPUT_FILE}",
    "* source_base_dir = None",
    "* verbose = True",
    "",
    "compound: main.cpp",
    "    kind: file",
    "        member: print_title",
    "            kind: function",
    "            Requirement: SwRequirements.sw_req_text_output",
    "        member: main",
    "            kind: function",
    "compound: main_group",
    "    kind: group",
    "compound: implements",
    "    kind: page (skipped)",
    "compound: src",
    "    kind: dir (skipped)",
    "",
]

# Empty directory with no XML files.
EMPTY_FOLDER = "./tests/utils/empty_folder"

# Folder doxygen ran in to generate the XML files in TEST_XML_FOLDER. It contains the sources.
TEST_SOURCE_BASE_DIR = "./examples/simple-cpp-application"

# Relative source path of the items in TEST_XML_FOLDER.
TEST_SOURCE_FILE = "src/main.cpp"

# Prefix of the warning, which is output if a resolved source file doesn't exist.
WARNING_SOURCE_FILE_NOT_FOUND = "Warning: Source file "

# Classes **********************************************************************

# Functions ********************************************************************

def _normalize_whitespace(text: str) -> str:
    # lobster-trace: SwTests.tc_help
    """
    Ignore whitespace-only differences in help output formatting.

    Args:
        text (str): The input text to normalize.

    Returns:
        str: The normalized text with all whitespace removed.
    """
    return "".join(text.split())

def _normalize_output_option_format(text: str) -> str:
    # lobster-trace: SwTests.tc_help
    """
    Argparse may render short options with or without the metavar in the options table.

    Args:
        text (str): The input text to normalize.

    Returns:
        str: The normalized text with the short option format standardized.
    """
    return text.replace("-oOUTPUT,--outputOUTPUT", "-o,--outputOUTPUT")

@pytest.fixture(autouse=True)
def _setup_and_teardown():
    # lobster-exclude: This is a simple helper function that prepares and cleanup the tests.
    """Before running the test, delete the LOBSTER file if it exists."""
    # Preparation:
    if Path(TEST_LOBSTER_OUTPUT_FILE).exists() and Path(TEST_LOBSTER_OUTPUT_FILE).is_file():
        Path(TEST_LOBSTER_OUTPUT_FILE).unlink()
    yield
    # Teardown:


def test_tc_help(record_property, capsys) -> None:
    # lobster-trace: SwTests.tc_help
    """
    Test the command-line interface (CLI) help message of the `main` function.

    Args:
        record_property (Any): Used to inject the test case reference into the test results.
        capsys (Any): Used to capture stdout and stderr.
    """
    record_property("lobster-trace", "SwTests.tc_help")

    expected_output_lines = [
        "usage: lobster-doxygen [-h] [--version] [-o OUTPUT] [--source-base-dir DIR] [-v]",
        "                       doxygen_xml_folder",
        "",
        "Convert doxygen XML output to lobster common interchange format.",
        "",
        "- The source code header requires a doxygen header with at least the @file tag.",
        "  - Rational: The doxygen XML output will consider the aliases on file level only if the file has the @file tag.",
        "- Tracing supports the following levels:",
        "  - Class/Struct/Union/Namespace",
        "  - Method",
        "  - Function",
        "- Tracing on file level is possible, but not recommended and therefore the tool will abort with an error.",
        "",
        "To specify a requirement use @implements{REQ}.",
        "To specify a justification use @justification{JUSTIFICATION}.",
        "",
        "positional arguments:",
        "  doxygen_xml_folder    Path to the doxygen XML output folder.",
        "",
        "options:",
        "  -h, --help            show this help message and exit",
        "  --version             show program's version number and exit",
        "  -o OUTPUT, --output OUTPUT",
        "                        Output file name. Default: lobster.json",
        "  --source-base-dir DIR",
        "                        Base folder of the relative source paths in the doxygen XML, usually the folder",
        "                        doxygen ran in. Relative source paths are resolved against it and written as",
        "                        absolute paths.",
        "  -v, --verbose         Enable verbose output.",
        "",
    ]

    expected_output_lines_ws_normalized = _normalize_whitespace("\n".join(expected_output_lines))
    expected_output_lines_normalized = _normalize_output_option_format(expected_output_lines_ws_normalized)

    sys.argv = ["lobster-doxygen", "--help"]

    with pytest.raises(SystemExit) as pytest_wrapped_e:
        main()

    captured = capsys.readouterr()

    output_lines_ws_normalized = _normalize_whitespace(captured.out)
    output_lines_normalized = _normalize_output_option_format(output_lines_ws_normalized)

    assert expected_output_lines_normalized == output_lines_normalized, "Program standard output not as expected."
    assert pytest_wrapped_e.type == SystemExit, "Program exit not as expected."
    assert pytest_wrapped_e.value.code == 0, "ExitCode not as expected."


def test_tc_version(record_property, capsys) -> None:
    # lobster-trace: SwTests.tc_version
    """
    Test the command-line interface (CLI) version message of the `main` function.

    Args:
        record_property (Any): Used to inject the test case reference into the test results.
        capsys (Any): Used to capture stdout and stderr.
    """
    record_property("lobster-trace", "SwTests.tc_version")

    expected_output_lines = [
        f"lobster-doxygen {__version__}",
        "",
    ]

    sys.argv = ["lobster-doxygen", "--version"]

    with pytest.raises(SystemExit) as pytest_wrapped_e:
        main()

    captured = capsys.readouterr()

    assert expected_output_lines == captured.out.split("\n"), "Program standard output not as expected."
    assert pytest_wrapped_e.type == SystemExit, "Program exit not as expected."
    assert pytest_wrapped_e.value.code == 0, "ExitCode not as expected."


def test_tc_output(record_property, capsys) -> None:
    # lobster-trace: SwTests.tc_output
    """
    Test to confirm that the program creates the expected output file when a '--output' argument
    is provided, and that it exits without error messages.

    Args:
        record_property (Any): Used to inject the test case reference into the test results.
        capsys (Any): Used to capture stdout and stderr.
    """
    record_property("lobster-trace", "SwTests.tc_output")

    sys.argv = ["lobster-doxygen", "--output", TEST_LOBSTER_OUTPUT_FILE, TEST_XML_FOLDER]

    main()

    captured = capsys.readouterr()
    error_output = captured.err.split("\n")

    assert error_output == [""], f"Program exit with error: {error_output}"
    assert Path(TEST_LOBSTER_OUTPUT_FILE).exists(), "Expected output file was not created"
    assert Path(TEST_LOBSTER_OUTPUT_FILE).is_file(), "Expected output path is not a file"


def test_tc_verbose(record_property, capsys) -> None:
    # lobster-trace: SwTests.tc_verbose
    """
    This test verifies the verbose output of the lobster-doxygen program when run with the -v (verbose) flag.
    It ensures that the program produces the expected stdout output when parsing the specified Doxygen XML
    directory.

    Args:
        record_property (Any): Used to inject the test case reference into the test results.
        capsys (Any): Used to capture stdout and stderr.
    """
    record_property("lobster-trace", "SwTests.tc_verbose")

    sys.argv = ["lobster-doxygen", "-v", "--output", TEST_LOBSTER_OUTPUT_FILE, TEST_XML_FOLDER]

    main()

    captured = capsys.readouterr()
    error_output = captured.err.split("\n")
    standard_output = captured.out.split("\n")

    assert error_output == [""], f"Program exit with error: {error_output}"
    assert STD_OUTPUT_WITH_VERBOSE == standard_output, "Standard output not as expected."


def test_tc_doxygen_xml_folder_program_with_positional_doxygen_xml_folder_argument(record_property) -> None:
    # lobster-trace: SwTests.tc_doxygen_xml_folder
    """
    Test calls program with positional doxygen_xml_folder path and checks that program returns
    success exit code.
    Args:
        record_property (Any): Used to inject the test case reference into the test results.
    """
    record_property("lobster-trace", "SwTests.tc_doxygen_xml_folder")

    sys.argv = ["lobster-doxygen", "--output", TEST_LOBSTER_OUTPUT_FILE, TEST_XML_FOLDER]

    exit_code = main()

    assert exit_code == 0, "Exit Code returns no success."


def test_tc_doxygen_xml_folder_program_without_positional_doxygen_xml_folder_argument(record_property) -> None:
    # lobster-trace: SwTests.tc_doxygen_xml_folder
    """
    Test calls program without positional doxygen_xml_folder path and checks that program returns
    no success exit code.

    Args:
        record_property (Any): Used to inject the test case reference into the test results.
    """
    record_property("lobster-trace", "SwTests.tc_doxygen_xml_folder")

    sys.argv = ["lobster-doxygen", "--output", TEST_LOBSTER_OUTPUT_FILE]

    with pytest.raises(SystemExit) as pytest_wrapped_e:
        main()

    assert pytest_wrapped_e.value.code != 0, "Exit Code returns success."


def _get_source_files_from_lobster_file(lobster_file_name: str) -> list[str]:
    # lobster-exclude: This is a simple helper function to read the LOBSTER file.
    """Read the LOBSTER file and return the source files of all items.

    Args:
        lobster_file_name (str): Path and file name of the LOBSTER file.

    Returns:
        list[str]: Source files of all items.
    """
    with open(lobster_file_name, "r", encoding="utf-8") as lobster_file:
        lobster_data = json.load(lobster_file)

    return [item["location"]["file"] for item in lobster_data["data"]]


def test_tc_source_base_dir_without_argument(record_property) -> None:
    # lobster-trace: SwTests.tc_source_base_dir
    """
    Test that the source paths are written as they are in the doxygen XML output, if the
    '--source-base-dir' argument is not provided.

    Args:
        record_property (Any): Used to inject the test case reference into the test results.
    """
    record_property("lobster-trace", "SwTests.tc_source_base_dir")

    sys.argv = ["lobster-doxygen", "--output", TEST_LOBSTER_OUTPUT_FILE, TEST_XML_FOLDER]

    exit_code = main()

    assert exit_code == 0, "Exit Code returns no success."
    source_files = _get_source_files_from_lobster_file(TEST_LOBSTER_OUTPUT_FILE)
    assert 0 < len(source_files), "No items in output file."
    assert all(source_file == TEST_SOURCE_FILE for source_file in source_files), "Source paths changed."


def test_tc_source_base_dir_with_relative_paths(record_property, capsys) -> None:
    # lobster-trace: SwTests.tc_source_base_dir
    """
    Test that relative source paths are resolved against the '--source-base-dir' folder and written
    as normalized absolute paths with forward slashes. No warning is output, because the source files exist.

    Args:
        record_property (Any): Used to inject the test case reference into the test results.
        capsys (Any): Used to capture stdout and stderr.
    """
    record_property("lobster-trace", "SwTests.tc_source_base_dir")

    # The '..' segments must be removed in the output.
    source_base_dir = "./tests/utils/../../" + TEST_SOURCE_BASE_DIR
    expected_source_file = Path(os.path.abspath(os.path.join(TEST_SOURCE_BASE_DIR, TEST_SOURCE_FILE))).as_posix()

    sys.argv = ["lobster-doxygen", "-v", "--output", TEST_LOBSTER_OUTPUT_FILE,
                "--source-base-dir", source_base_dir, TEST_XML_FOLDER]

    exit_code = main()

    captured = capsys.readouterr()

    assert exit_code == 0, "Exit Code returns no success."
    assert WARNING_SOURCE_FILE_NOT_FOUND not in captured.err, f"Unexpected warning: {captured.err}"
    source_files = _get_source_files_from_lobster_file(TEST_LOBSTER_OUTPUT_FILE)
    assert 0 < len(source_files), "No items in output file."
    assert all(source_file == expected_source_file for source_file in source_files), \
        f"Source paths not as expected: {source_files}"


def test_tc_source_base_dir_with_missing_source_file(record_property, capsys) -> None:
    # lobster-trace: SwTests.tc_source_base_dir
    """
    Test that a warning is output once per missing source file, if the resolved source file doesn't exist,
    and that the output file is written anyway.

    Args:
        record_property (Any): Used to inject the test case reference into the test results.
        capsys (Any): Used to capture stdout and stderr.
    """
    record_property("lobster-trace", "SwTests.tc_source_base_dir")

    expected_source_file = Path(os.path.abspath(os.path.join(EMPTY_FOLDER, TEST_SOURCE_FILE))).as_posix()

    sys.argv = ["lobster-doxygen", "-v", "--output", TEST_LOBSTER_OUTPUT_FILE,
                "--source-base-dir", EMPTY_FOLDER, TEST_XML_FOLDER]

    exit_code = main()

    captured = capsys.readouterr()
    warnings = [line for line in captured.err.split("\n") if line.startswith(WARNING_SOURCE_FILE_NOT_FOUND)]

    assert exit_code == 0, "Exit Code returns no success."
    assert warnings == [f"{WARNING_SOURCE_FILE_NOT_FOUND}{expected_source_file} not found. Check --source-base-dir."], \
        f"Warnings not as expected: {captured.err}"
    assert Path(TEST_LOBSTER_OUTPUT_FILE).is_file(), "Expected output file was not created"


def test_tc_source_base_dir_with_non_existing_folder(record_property, capsys) -> None:
    # lobster-trace: SwTests.tc_source_base_dir
    """
    Test that the program aborts with an error, if the '--source-base-dir' folder doesn't exist.

    Args:
        record_property (Any): Used to inject the test case reference into the test results.
        capsys (Any): Used to capture stdout and stderr.
    """
    record_property("lobster-trace", "SwTests.tc_source_base_dir")

    non_existing_folder = "./tests/utils/non_existing_folder"

    sys.argv = ["lobster-doxygen", "--output", TEST_LOBSTER_OUTPUT_FILE,
                "--source-base-dir", non_existing_folder, TEST_XML_FOLDER]

    exit_code = main()

    captured = capsys.readouterr()

    assert exit_code == 3, "Exit Code not as expected."
    assert f"Error: Source base folder {non_existing_folder} doesn't exist." in captured.err, \
        f"Error output not as expected: {captured.err}"
    assert not Path(TEST_LOBSTER_OUTPUT_FILE).exists(), "Output file was created"


def test_tc_source_base_dir_keeps_absolute_and_empty_paths(record_property) -> None:
    # lobster-trace: SwTests.tc_source_base_dir
    """
    Test that absolute source paths and empty source paths (e.g. groups) stay unchanged and
    that the children of an item are resolved too.

    Args:
        record_property (Any): Used to inject the test case reference into the test results.
    """
    record_property("lobster-trace", "SwTests.tc_source_base_dir")

    absolute_path = Path(os.path.abspath(os.path.join(TEST_SOURCE_BASE_DIR, TEST_SOURCE_FILE))).as_posix()

    group_item = LobsterItem("group")
    group_item.file_name = ""

    absolute_item = LobsterItem("absolute")
    absolute_item.file_name = absolute_path

    child_item = LobsterItem("child")
    child_item.file_name = TEST_SOURCE_FILE
    group_item.append_lobster_child(child_item)

    _make_source_paths_absolute([group_item, absolute_item], TEST_SOURCE_BASE_DIR)

    assert group_item.file_name == "", "Empty source path changed."
    assert absolute_item.file_name == absolute_path, "Absolute source path changed."
    assert child_item.file_name == absolute_path, "Relative source path of child not resolved."


# Main *************************************************************************
