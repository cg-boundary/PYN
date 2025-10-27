# ------------------------------------------------------------------------------- #
# IMPORTS
# ------------------------------------------------------------------------------- #

# Blender
from bpy.types import WindowManager
from bpy.props import PointerProperty
# Addon
from .addon_prefs import PYN_ADDON_Prefs
from .addon_settings import PYN_PROP_AddonSettings
# Node Process Operator
from .node_proc_operator import (
    PYN_PROPS_ProcOperatorProp,
    PYN_PROPS_ProcOperator,
    PYN_PROPS_ProcOperators,
)
# Text
from .text_module_importer import PYN_PROPS_TextModuleImporter

# ------------------------------------------------------------------------------- #
# REGISTER
# ------------------------------------------------------------------------------- #

CLASSES = (
    # Node Process Operator
    PYN_PROPS_ProcOperatorProp,
    PYN_PROPS_ProcOperator,
    PYN_PROPS_ProcOperators,
    # Text
    PYN_PROPS_TextModuleImporter,
    # Addon
    PYN_PROP_AddonSettings,
    PYN_ADDON_Prefs,
)


def register():
    # Classes
    from bpy.utils import register_class
    for cls in CLASSES:
        register_class(cls)


def unregister():
    # Classes
    from bpy.utils import unregister_class
    for cls in reversed(CLASSES):
        unregister_class(cls)
