# ------------------------------------------------------------------------------- #
# IMPORTS
# ------------------------------------------------------------------------------- #

import bpy
from bpy.types import Text
from ..utils.ntree import poll_for_node_editor_and_tree_and_node
from ..utils.text import (
    set_text_editor_text,
    set_text_to_space,
    create_text_editor_window_get_space,
)

# ------------------------------------------------------------------------------- #
# OPERATOR
# ------------------------------------------------------------------------------- #

class PYN_OT_NodeSetScript(bpy.types.Operator):
    '''Node Set Script'''
    bl_label = "Node Set Script"
    bl_idname = 'pyn.node_set_script'
    bl_options = {'REGISTER', 'UNDO'}

    @classmethod
    def poll(cls, context):
        if poll_for_node_editor_and_tree_and_node(context):
            if hasattr(context.node, 'var_data') and isinstance(context.node.var_data, Text):
                return True
        return False


    def execute(self, context):
        node = context.node
        script = node.var_data
        # Open Editor
        if set_text_editor_text(text_block=script):
            self.report({'INFO'}, "Script set")
            return {'FINISHED'}
        # New Editor
        space = create_text_editor_window_get_space()
        if set_text_to_space(space, script):
            self.report({'INFO'}, "Script set")
            return {'FINISHED'}
        # Whomp Whomp
        self.report({'ERROR'}, "Script not set")
        return {'CANCELLED'}
