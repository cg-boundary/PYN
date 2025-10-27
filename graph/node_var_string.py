# ------------------------------------------------------------------------------- #
# IMPORTS
# ------------------------------------------------------------------------------- #

from bpy.props import StringProperty
from .node_base import PYN_Node

# ------------------------------------------------------------------------------- #
# NODE
# ------------------------------------------------------------------------------- #

class PYN_StringVariableNode(PYN_Node):
    bl_idname = 'PYN_StringVariableNode'
    bl_label = "String Variable"
    bl_icon = 'MEMORY'
    var_data : StringProperty(default="")


    def init(self, context):
        # Data
        self.init_node_data(node_type='VARIABLE', data_type='STRING')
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
        row.prop(self, "var_data", text="")

