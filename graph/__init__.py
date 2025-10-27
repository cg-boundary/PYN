# ------------------------------------------------------------------------------- #
# IMPORTS
# ------------------------------------------------------------------------------- #

# Blender
import bpy
from bl_ui import node_add_menu
# Utils
from ..utils.ntree import NODE_TREE_ID
# Tree
from .tree import PYN_NodeTree
# Sockets
from .socket_process import PYN_ProcessSocket
from .socket_variable import PYN_VariableSocket
# Nodes Eval
from .node_eval_graph import PYN_GraphEvaluateNode
from .node_eval_handlers import PYN_HandlersEvaluateNode
# Nodes Process
from .node_proc_operator import PYN_OperatorProcessNode
from .node_proc_script import PYN_ScriptProcessNode
# Nodes Variable
from .node_var_boolean import PYN_BooleanVariableNode
from .node_var_float import PYN_FloatVariableNode
from .node_var_integer import PYN_IntVariableNode
from .node_var_object import PYN_ObjectVariableNode
from .node_var_script import PYN_ScriptVariableNode
from .node_var_string import PYN_StringVariableNode
from .node_var_vector import PYN_VectorVariableNode

# ------------------------------------------------------------------------------- #
# FUNCTIONS
# ------------------------------------------------------------------------------- #

class GRAPH:
    TREE = PYN_NodeTree
    class SOCKETS:
        PROCESS = PYN_ProcessSocket
        VARIABLE = PYN_VariableSocket
        ALL = (PROCESS, VARIABLE)
    class NODES:
        class EVALUATE:
            GRAPH = PYN_GraphEvaluateNode
            HANDLERS = PYN_HandlersEvaluateNode
            ALL = (GRAPH, HANDLERS)
        class PROCESS:
            OPERATOR = PYN_OperatorProcessNode
            SCRIPT = PYN_ScriptProcessNode
            ALL = (OPERATOR, SCRIPT)
        class VARIABLE:
            BOOLEAN = PYN_BooleanVariableNode
            FLOAT = PYN_FloatVariableNode
            INT = PYN_IntVariableNode
            OBJECT = PYN_ObjectVariableNode
            SCRIPT = PYN_ScriptVariableNode
            STRING = PYN_StringVariableNode
            VECTOR = PYN_VectorVariableNode
            ALL = (BOOLEAN, FLOAT, INT, OBJECT, SCRIPT, STRING, VECTOR)
        ALL = (*EVALUATE.ALL, *PROCESS.ALL, *VARIABLE.ALL)
    ALL = (TREE, *SOCKETS.ALL, *NODES.ALL,)

# ------------------------------------------------------------------------------- #
# FUNCTIONS
# ------------------------------------------------------------------------------- #

def draw_add_menu(self, context):
    layout = self.layout
    if context.space_data.tree_type == NODE_TREE_ID:
        layout.separator(type='LINE')
        for node_cls in GRAPH.NODES.VARIABLE.ALL:
            node_add_menu.add_node_type(layout, node_cls.bl_idname)
        layout.separator(type='LINE')
        for node_cls in GRAPH.NODES.PROCESS.ALL:
            node_add_menu.add_node_type(layout, node_cls.bl_idname)
        layout.separator(type='LINE')
        for node_cls in GRAPH.NODES.EVALUATE.ALL:
            node_add_menu.add_node_type(layout, node_cls.bl_idname)

# ------------------------------------------------------------------------------- #
# REGISTER
# ------------------------------------------------------------------------------- #

def register():
    # Classes
    from bpy.utils import register_class
    for cls in GRAPH.ALL:
        register_class(cls)
    # Menu
    bpy.types.NODE_MT_add.append(draw_add_menu)
    # Handles
    from . import node_eval_handlers
    node_eval_handlers.register()


def unregister():
    # Handles
    from . import node_eval_handlers
    node_eval_handlers.unregister()
    # Menu
    bpy.types.NODE_MT_add.remove(draw_add_menu)
    # Classes
    from bpy.utils import unregister_class
    for cls in reversed(GRAPH.ALL):
        unregister_class(cls)
