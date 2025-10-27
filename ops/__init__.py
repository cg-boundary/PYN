# ------------------------------------------------------------------------------- #
# IMPORTS
# ------------------------------------------------------------------------------- #

# Nodes
from .node_add_all import PYN_OT_NodeAddAll
from .node_add_setup import PYN_OT_NodeAddSetup
from .node_create_script import PYN_OT_NodeCreateScript
from .node_eval_graph import PYN_OT_NodeEvalGraph
from .node_proc_operator import PYN_OT_NodeProcessOperator
from .node_set_script import PYN_OT_NodeSetScript
# Text
from .text_editor import PYN_OT_TextEditor
from .text_module_importer import PYN_OT_TextModuleImporter
from .text_module_inspector import PYN_OT_TextModuleInspector

# ------------------------------------------------------------------------------- #
# REGISTER
# ------------------------------------------------------------------------------- #

CLASSES = (
    # Nodes
    PYN_OT_NodeAddAll,
    PYN_OT_NodeAddSetup,
    PYN_OT_NodeCreateScript,
    PYN_OT_NodeEvalGraph,
    PYN_OT_NodeProcessOperator,
    PYN_OT_NodeSetScript,
    # Text
    PYN_OT_TextEditor,
    PYN_OT_TextModuleImporter,
    PYN_OT_TextModuleInspector,
)


def register():
    from bpy.utils import register_class
    for cls in CLASSES:
        register_class(cls)


def unregister():
    from bpy.utils import unregister_class
    for cls in reversed(CLASSES):
        unregister_class(cls)
