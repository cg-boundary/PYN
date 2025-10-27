# ------------------------------------------------------------------------------- #
# IMPORTS
# ------------------------------------------------------------------------------- #

from bpy.types import Text
from bpy.props import PointerProperty
import traceback
from types import ModuleType
from .node_base import PYN_Node

# ------------------------------------------------------------------------------- #
# NODE
# ------------------------------------------------------------------------------- #

class PYN_ScriptVariableNode(PYN_Node):
    bl_idname = 'PYN_ScriptVariableNode'
    bl_label = "Script Variable"
    bl_icon = 'MEMORY'
    var_data : PointerProperty(type=Text)


    def init(self, context):
        # Data
        self.init_node_data(node_type='VARIABLE', data_type='SCRIPT')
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
        # Ops
        row = layout.row(align=True)
        row.operator('pyn.node_set_script', text="Edit", icon='GREASEPENCIL')
        props = row.operator('pyn.node_create_script', text="New", icon='FILE_NEW')
        props.script_type = 'PROCESS_OUTPUT'


    def process(self):
        script = self.var_data
        if not isinstance(script, Text):
            return None, None

        module = script.as_module()
        if not isinstance(module, ModuleType):
            return None, None
        if not hasattr(module, 'process_output'):
            return None, None
        if not callable(module.process_output):
            return None, None

        try:
            ret = module.process_output()
            return self.var_name, ret
        except Exception as e:
            traceback.print_exc()
        return None, None
