# ------------------------------------------------------------------------------- #
# IMPORTS
# ------------------------------------------------------------------------------- #

from bpy.props import FloatVectorProperty
from .node_base import PYN_Node

# ------------------------------------------------------------------------------- #
# NODE
# ------------------------------------------------------------------------------- #

class PYN_VectorVariableNode(PYN_Node):
    bl_idname = 'PYN_VectorVariableNode'
    bl_label = "Vector Variable"
    bl_icon = 'MEMORY'
    use_custom_color = True
    color_tag = 'VECTOR'
    var_data : FloatVectorProperty(default=(0.0, 0.0, 0.0), subtype='XYZ', size=3)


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
        row.use_property_split = True
        col = row.column()
        row = col.row(align=True)
        row.use_property_decorate = False
        row.prop(self, 'var_data', text="")
