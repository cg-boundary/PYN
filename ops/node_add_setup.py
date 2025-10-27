# ------------------------------------------------------------------------------- #
# IMPORTS
# ------------------------------------------------------------------------------- #

import bpy
from bpy.props import EnumProperty
from ..utils import ntree
from ..graph import GRAPH

# ------------------------------------------------------------------------------- #
# OPERATOR
# ------------------------------------------------------------------------------- #

PRESET_OPTS = (
    ('BASIC', "Basic", ""),
)

class PYN_OT_NodeAddSetup(bpy.types.Operator):
    '''Node Add Setup'''
    bl_label = "Node Add Setup"
    bl_idname = 'pyn.node_add_setup'
    bl_options = {'REGISTER', 'UNDO'}
    preset_type : EnumProperty(items=PRESET_OPTS, name="Preset Type", default='BASIC')

    @classmethod
    def poll(cls, context):
        return ntree.poll_for_node_editor_and_tree(context)


    def execute(self, context):
        tree = context.space_data.edit_tree
        if self.preset_type == 'BASIC':
            preset_basic(tree)

        self.report({'INFO'}, "Added Nodes")
        return {'FINISHED'}


def preset_basic(tree):
    VARS = GRAPH.NODES.VARIABLE
    PROC = GRAPH.NODES.PROCESS
    EVAL = GRAPH.NODES.EVALUATE
    x = 250
    y = 200
    v_node_obj = ntree.create_node(tree, VARS.OBJECT, (-x,  0))
    v_node_vec = ntree.create_node(tree, VARS.VECTOR, (-x, -y))
    p_node_scr = ntree.create_node(tree, PROC.SCRIPT, ( 0,  0))
    e_node_gra = ntree.create_node(tree, EVAL.GRAPH , ( x,  0))
    v_node_obj.var_name = "OBJ"
    v_node_vec.var_name = "LOC"
    ntree.link_variable_sockets(tree, v_node_vec, p_node_scr)
    ntree.link_variable_sockets(tree, v_node_obj, p_node_scr)
    ntree.link_process_sockets(tree, p_node_scr, e_node_gra)
