# ------------------------------------------------------------------------------- #
# IMPORTS
# ------------------------------------------------------------------------------- #

from bpy.props import BoolProperty
from .node_base import PYN_Node

# ------------------------------------------------------------------------------- #
# NODE
# ------------------------------------------------------------------------------- #

class PYN_BooleanVariableNode(PYN_Node):
    bl_idname = 'PYN_BooleanVariableNode'
    bl_label = "Boolean Variable"
    bl_icon = 'MEMORY'
    var_data : BoolProperty(default=False)


    def init(self, context):
        # Data
        self.init_node_data(node_type='VARIABLE', data_type='BOOL')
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
        row.prop(self, 'var_data', text=str(self.var_data))

