"""This module provides version and author information.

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
import importlib.metadata as meta
import os
import sys
import tomllib

# Variables ********************************************************************

__version__ = "???"
__author__ = "???"
__email__ = "???"
__repository__ = "???"
__license__ = "???"

# Classes **********************************************************************

# Functions ********************************************************************


def resource_path(relative_path):
    # lobster-trace: SwRequirements.sw_req_cli_version
    """Get the absolute path to the resource, works for dev and for PyInstaller"""
    try:
        # PyInstaller creates a temp folder and stores path in _MEIPASS
        # pylint: disable=protected-access
        # pylint: disable=no-member
        base_path = sys._MEIPASS
    except Exception:  # pylint: disable=broad-except
        base_path = os.path.abspath(".")

    return os.path.join(base_path, relative_path)


def init_from_metadata():
    # lobster-trace: SwRequirements.sw_req_cli_version
    """Initialize dunders from importlib.metadata
    Requires that the package was installed.

    Returns:
        list: Tool related information
    """

    my_metadata = meta.metadata("lobster-doxygen")

    return (
        my_metadata.get("Version", "Unknown"),
        my_metadata.get("Author", "Unknown"),
        my_metadata.get("Author-email", "Unknown"),
        my_metadata.get("Project-URL", "Unknown").replace("repository, ", ""),
        my_metadata.get("License", "Unknown"),
    )


def init_from_toml():
    # lobster-trace: SwRequirements.sw_req_cli_version
    """Initialize dunders from pypackage.toml file

    Tried if package wasn't installed.

    Returns:
        list: Tool related information
    """

    toml_file = resource_path("pyproject.toml")
    with open(toml_file, "rb") as file:
        data = tomllib.load(file)


    # Handle license as either a string or a dictionary.
    license_field = data["project"]["license"]
    if isinstance(license_field, dict):
        license_text = license_field.get("text", "???")
    else:
        license_text = license_field

    return (
        data["project"]["version"],
        data["project"]["authors"][0]["name"],
        data["project"]["authors"][0]["email"],
        data["project"]["urls"]["repository"],
        license_text,
    )


# Main *************************************************************************


try:
    __version__, __author__, __email__, __repository__, __license__ = init_from_metadata()

except meta.PackageNotFoundError:
    __version__, __author__, __email__, __repository__, __license__ = init_from_toml()
