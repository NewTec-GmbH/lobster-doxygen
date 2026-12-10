"""Common test data, shared by the test modules.

Author: Andreas Merkle (andreas.merkle@newtec.de)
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

# Variables ********************************************************************

# LOBSTER output file that is created and deleted for tests.
TEST_LOBSTER_OUTPUT_FILE = "./tests/utils/output-test.json"

# Directory with Doxygen XML files.
TEST_XML_FOLDER = "./tests/utils/xml"

# Empty directory with no XML files.
EMPTY_FOLDER = "./tests/utils/empty_folder"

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

# Classes **********************************************************************

# Functions ********************************************************************

# Main *************************************************************************
