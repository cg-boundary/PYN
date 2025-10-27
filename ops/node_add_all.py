# ------------------------------------------------------------------------------- #
# IMPORTS
# ------------------------------------------------------------------------------- #

import bpy
from ..utils import ntree
from ..graph import GRAPH

# ------------------------------------------------------------------------------- #
# OPERATOR
# ------------------------------------------------------------------------------- #

class PYN_OT_NodeAddAll(bpy.types.Operator):
    '''Node Add All'''
    bl_label = "Nodes Add All"
    bl_idname = 'pyn.node_add_all'
    bl_options = {'REGISTER', 'UNDO'}

    @classmethod
    def poll(cls, context):
        return ntree.poll_for_node_editor_and_tree(context)


    def execute(self, context):
        tree = context.space_data.edit_tree
        for i, nodes in enumerate((GRAPH.NODES.VARIABLE.ALL, GRAPH.NODES.PROCESS.ALL, GRAPH.NODES.EVALUATE.ALL)):
            for j, node in enumerate(nodes):
                ntree.create_node(tree, node, (250*j, 250*i))
        self.report({'INFO'}, "Added All Nodes")
        return {'FINISHED'}
