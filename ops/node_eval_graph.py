# ------------------------------------------------------------------------------- #
# IMPORTS
# ------------------------------------------------------------------------------- #

import bpy
from ..utils.ntree import poll_for_node_editor_and_tree_and_node

# ------------------------------------------------------------------------------- #
# OPERATOR
# ------------------------------------------------------------------------------- #

class PYN_OT_NodeEvalGraph(bpy.types.Operator):
    '''Node Evaluate Graph '''
    bl_label = "Node Evaluate Graph"
    bl_idname = 'pyn.node_eval_graph'
    bl_options = {'REGISTER', 'UNDO'}

    @classmethod
    def poll(cls, context):
        return poll_for_node_editor_and_tree_and_node(context)


    def execute(self, context):
        node = context.node
        if not hasattr(node, 'node_type'):
            self.report({'ERROR'}, "Wrong node type")
            return {'CANCELLED'}

        if node.node_type != 'EVALUATE':
            self.report({'ERROR'}, "Wrong node type")
            return {'CANCELLED'}

        if node.process():
            self.report({'INFO'}, "Evaluation Success")
            return {'FINISHED'}

        self.report({'ERROR'}, "Evaluation Failed")
        return {'CANCELLED'}
