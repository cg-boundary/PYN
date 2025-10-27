# ------------------------------------------------------------------------------- #
# IMPORTS
# ------------------------------------------------------------------------------- #

import bpy
from bpy.props import BoolProperty
from .node_base import PYN_Node

# ------------------------------------------------------------------------------- #
# NODE
# ------------------------------------------------------------------------------- #

class PYN_GraphEvaluateNode(PYN_Node):
    bl_idname = 'PYN_GraphEvaluateNode'
    bl_label = 'Graph Evaluate'
    bl_icon = 'EXPERIMENTAL'
    save_file : BoolProperty(name="Save File", default=True, description="Save the Blender file before processing the graph")


    def init(self, context):
        # Data
        self.init_node_data(node_type='EVALUATE', data_type='NONE')
        # Inputs
        self.add_input_process_socket()


    def draw_buttons(self, context, layout):
        row = layout.row()
        row.operator('pyn.node_eval_graph', text="Evaluate", icon='PLAY')
        row = layout.row()
        row.prop(self, 'save_file')


    def process(self):
        if self.save_file:
            if bpy.context.blend_data.is_saved:
                bpy.ops.wm.save_mainfile('INVOKE_DEFAULT')
            else:
                bpy.ops.wm.save_as_mainfile('INVOKE_DEFAULT')
                return False

        nodes = self.back_trace_input_process_socket()
        nodes.reverse()
        for node in nodes:
            if node.node_type == 'PROCESS':
                valid = node.process()
                if not valid:
                    return False
        return True
