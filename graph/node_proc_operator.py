# ------------------------------------------------------------------------------- #
# IMPORTS
# ------------------------------------------------------------------------------- #

import bpy
from bpy.props import PointerProperty
import traceback
from ..utils.props import create_uuid
from ..props.node_proc_operator import PYN_PROPS_ProcOperators
from .node_base import PYN_Node

# ------------------------------------------------------------------------------- #
# NODE
# ------------------------------------------------------------------------------- #

class PYN_OperatorProcessNode(PYN_Node):
    bl_idname = 'PYN_OperatorProcessNode'
    bl_label = 'Operator Process'
    bl_icon = 'PIVOT_CURSOR'
    bl_width_default = 185
    ops : PointerProperty(type=PYN_PROPS_ProcOperators)


    def init(self, context):
        # Data
        self.init_node_data(node_type='PROCESS', data_type='STRING')
        # Inputs
        self.add_input_process_socket()
        # Outputs
        self.add_output_process_socket()
        # Props
        self.ops.node_uuid = self.uuid


    def copy(self, node:None):
        super().copy(node)
        self.ops.uuid = self.uuid


    def draw_buttons(self, context, layout):
        self.ops.draw(context, layout)


    def process(self):
        try:
            strings = self.ops.get_execute_strings()
            for string in strings:
                print(string)
                exec(string)
        except Exception as e:
            traceback.print_exc()
        return True
