# ------------------------------------------------------------------------------- #
# IMPORTS
# ------------------------------------------------------------------------------- #

from bpy.types import PropertyGroup
from bpy.props import PointerProperty
from .text_module_importer import PYN_PROPS_TextModuleImporter

# ------------------------------------------------------------------------------- #
# PROPS
# ------------------------------------------------------------------------------- #

class PYN_PROP_AddonSettings(PropertyGroup):
    text_module_importer : PointerProperty(type=PYN_PROPS_TextModuleImporter)
