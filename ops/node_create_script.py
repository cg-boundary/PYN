# ------------------------------------------------------------------------------- #
# IMPORTS
# ------------------------------------------------------------------------------- #

import bpy
from bpy.props import EnumProperty
from ..utils.ntree import poll_for_node_editor_and_tree_and_node
from ..utils.text import create_text_block
from ..resources.scripts import TEMPLATES, fill_text_block

# ------------------------------------------------------------------------------- #
# OPERATOR
# ------------------------------------------------------------------------------- #

SCRIPT_TYPE_OPTS = (
    ('PROCESS_INPUT' , "Process Input" , ""),
    ('PROCESS_OUTPUT', "Process Output", ""),
    ('PROCESS_SHADER', "Process Shader", ""),
)

class PYN_OT_NodeCreateScript(bpy.types.Operator):
    '''Node Create Script'''
    bl_label = "Node Create Script"
    bl_idname = 'pyn.node_create_script'
    bl_options = {'REGISTER', 'UNDO'}
    script_type : EnumProperty(items=SCRIPT_TYPE_OPTS, name="Script Type", default='PROCESS_INPUT')

    @classmethod
    def poll(cls, context):
        return poll_for_node_editor_and_tree_and_node(context)


    def execute(self, context):
        node = context.node
        text_block = create_text_block(name="Script")

        template = None
        if self.script_type == 'PROCESS_INPUT':
            template = TEMPLATES.PROCESS_INPUT
        elif self.script_type == 'PROCESS_OUTPUT':
            template = TEMPLATES.PROCESS_OUTPUT
        elif self.script_type == 'PROCESS_SHADER':
            template = TEMPLATES.PROCESS_SHADER

        fill_text_block(text_block, template)
        node.var_data = text_block

        self.report({'INFO'}, "Created Script")
        return {'FINISHED'}
