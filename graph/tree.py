# ------------------------------------------------------------------------------- #
# IMPORTS
# ------------------------------------------------------------------------------- #

from bpy.props import StringProperty
from bpy.types import NodeTree
from ..utils.ntree import NODE_TREE_ID
from ..utils.props import get_uuid

# ------------------------------------------------------------------------------- #
# TREE
# ------------------------------------------------------------------------------- #

class PYN_NodeTree(NodeTree):
    '''Python Nodes'''
    bl_idname = NODE_TREE_ID
    bl_label = "PyNodes"
    bl_icon = 'FILE_SCRIPT'
    uuid : StringProperty(default="", get=get_uuid)

# ------------------------------------------------------------------------------- #
# REGISTER
# ------------------------------------------------------------------------------- #

CLASSES = (
    PYN_NodeTree,
)

def register():
    from bpy.utils import register_class
    for cls in CLASSES:
        register_class(cls)


def unregister():
    from bpy.utils import unregister_class
    for cls in reversed(CLASSES):
        unregister_class(cls)
