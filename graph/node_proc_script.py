# ------------------------------------------------------------------------------- #
# IMPORTS
# ------------------------------------------------------------------------------- #

from bpy.types import Text
from bpy.props import BoolProperty, PointerProperty
import traceback
from types import ModuleType
from .node_base import PYN_Node

# ------------------------------------------------------------------------------- #
# NODE
# ------------------------------------------------------------------------------- #

class PYN_ScriptProcessNode(PYN_Node):
    bl_idname = 'PYN_ScriptProcessNode'
    bl_label = 'Script Process'
    bl_icon = 'FILE_SCRIPT'
    var_data : PointerProperty(type=Text, name="Variable Data")
    show_input_variables : BoolProperty(name="Show Input Variables", default=False)


    def init(self, context):
        # Data
        self.init_node_data(node_type='PROCESS', data_type='SCRIPT')
        # Inputs
        self.add_input_process_socket()
        self.add_input_variable_socket()
        # Outputs
        self.add_output_process_socket()


    def draw_buttons(self, context, layout):
        # Flags
        script_set = isinstance(self.var_data, Text)
        # Value
        row = layout.row()
        row.alert = not script_set
        row.prop(self, 'var_data', text="")
        # Ops
        row = layout.row(align=True)
        row.operator('pyn.node_set_script', text="Edit", icon='GREASEPENCIL')
        props = row.operator('pyn.node_create_script', text="New", icon='FILE_NEW')
        props.script_type = 'PROCESS_INPUT'
        # Variables
        box = layout.box()
        row = box.row()
        row.label(text="Input Variables")
        row.prop(self, 'show_input_variables', text="", icon='DOWNARROW_HLT' if self.show_input_variables else 'RIGHTARROW')
        if self.show_input_variables:
            variables = self.get_input_variables(process_scripts=False)
            for name in variables.keys():
                row = box.row()
                row.label(text=name)


    def process(self):
        script = self.var_data
        if not isinstance(script, Text):
            return False

        module = script.as_module()
        if not isinstance(module, ModuleType):
            return False
        if not hasattr(module, 'process_input'):
            return False
        if not callable(module.process_input):
            return False

        try:
            variables = self.get_input_variables(process_scripts=True)
            module.process_input(variables)
            return True
        except Exception as e:
            traceback.print_exc()
        return False
