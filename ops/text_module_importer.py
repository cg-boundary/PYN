# ------------------------------------------------------------------------------- #
# IMPORTS
# ------------------------------------------------------------------------------- #

import bpy
from bpy.types import Text
from bpy.props import StringProperty
from ..utils.text import poll_text_editor_and_text_block

# ------------------------------------------------------------------------------- #
# OPERATOR
# ------------------------------------------------------------------------------- #

class PYN_OT_TextModuleImporter(bpy.types.Operator):
    '''Text Module Importer'''
    bl_label = "Text Module Importer"
    bl_idname = 'pyn.text_module_importer'
    bl_options = {'REGISTER', 'UNDO'}
    module_name : StringProperty(default="", options={'SKIP_SAVE'})

    @classmethod
    def poll(cls, context):
        return poll_text_editor_and_text_block(context)


    def execute(self, context):
        # Unset
        if not self.module_name:
            return {'CANCELLED'}

        # Source
        splits = self.module_name.rsplit('.', 1)
        source = ""
        if len(splits) == 1:
            source = f"import {splits[0]}\n"
        elif len(splits) == 2:
            source = f"from {splits[0]} import {splits[1]}\n"

        # Source Check
        if not source:
            return {'CANCELLED'}

        # Text Block
        space = context.space_data
        text_block:Text = space.text
        index = text_block.current_line_index

        # Line Set
        if text_block.current_character != 0:
            text_block.write('\n')
            text_block.cursor_set(index + 1)
            index += 1

        # Write
        text_block.write(source)
        text_block.cursor_set(index + 1)

        return {'FINISHED'}
