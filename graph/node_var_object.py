# ------------------------------------------------------------------------------- #
# IMPORTS
# ------------------------------------------------------------------------------- #

from bpy.types import Object
from bpy.props import PointerProperty
from .node_base import PYN_Node

# ------------------------------------------------------------------------------- #
# NODE
# ------------------------------------------------------------------------------- #

class PYN_ObjectVariableNode(PYN_Node):
    bl_idname = 'PYN_ObjectVariableNode'
    bl_label = "Object Variable"
    bl_icon = 'MEMORY'
    var_data : PointerProperty(type=Object)


    def init(self, context):
        # Data
        self.init_node_data(node_type='VARIABLE', data_type='OBJECT')
        # Outputs
        self.add_output_variable_socket()


    def draw_buttons(self, context, layout):
        # Name
        row = layout.row()
        row.label(text="Variable Name")
        row = layout.row()
        row.prop(self, 'var_name', text="")
        # Value
        row = layout.row()
        row.alert = not isinstance(self.var_data, Object)
        row.prop(self, 'var_data', text="")

