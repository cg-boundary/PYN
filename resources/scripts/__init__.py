# ------------------------------------------------------------------------------- #
# IMPORTS
# ------------------------------------------------------------------------------- #

import bpy
import os
from bpy.types import (
    Text,
)

# ------------------------------------------------------------------------------- #
# CONSTANTS
# ------------------------------------------------------------------------------- #

class TEMPLATES:
    NONE = None
    PROCESS_INPUT  = "process_input.py"
    PROCESS_OUTPUT = "process_output.py"
    PROCESS_SHADER = "process_shader.py"

# ------------------------------------------------------------------------------- #
# FUNCTIONS
# ------------------------------------------------------------------------------- #

def module_directory():
    return os.path.dirname(os.path.abspath(__file__))


def get_file_content(file_name=""):
    file_path = os.path.join(module_directory(), file_name)
    code = None
    if os.path.exists(file_path):
        with open(file_path, "r") as stream:
            code = stream.read()
    return code


def fill_text_block(text_block:Text, template=TEMPLATES.NONE):
    if TEMPLATES == None:
        return False
    if isinstance(text_block, Text):
        if isinstance(template, str):
            code = get_file_content(file_name=template)
            if code:
                text_block.from_string(code)
                return True
    return False
