# ------------------------------------------------------------------------------- #
# IMPORTS
# ------------------------------------------------------------------------------- #

from bpy.props import IntProperty
from .node_base import PYN_Node

# ------------------------------------------------------------------------------- #
# NODE
# ------------------------------------------------------------------------------- #

class PYN_IntVariableNode(PYN_Node):
    bl_idname = 'PYN_IntVariableNode'
    bl_label = "Integer Variable"
    bl_icon = 'MEMORY'
    var_data : IntProperty(default=0)


    def init(self, context):
        # Data
        self.init_node_data(node_type='VARIABLE', data_type='INT')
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
        row.prop(self, 'var_data', text="")

