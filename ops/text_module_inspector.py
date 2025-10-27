# ------------------------------------------------------------------------------- #
# IMPORTS
# ------------------------------------------------------------------------------- #

import bpy
from bpy.props import StringProperty
from ..utils.addon import user_prefs
from ..utils.text import poll_text_editor_and_text_block

# ------------------------------------------------------------------------------- #
# OPERATOR
# ------------------------------------------------------------------------------- #

class PYN_OT_TextModuleInspector(bpy.types.Operator):
    '''Text Module Inspector'''
    bl_label = "Text Module Inspector"
    bl_idname = 'pyn.text_module_inspector'
    bl_options = {'REGISTER', 'UNDO'}
    module_name : StringProperty(default="", options={'SKIP_SAVE'})

    @classmethod
    def poll(cls, context):
        return poll_text_editor_and_text_block(context)


    def execute(self, context):
        prefs = user_prefs()
        tmi = prefs.settings.text_module_importer
        req_names = self.module_name.split('.')
        cur_names = tmi.module_name.split('.')

        if self.module_name == tmi.module_name:
            req_names.pop()
            tmi.module_name = '.'.join(req_names)
        elif len(req_names) == 1 and req_names[0] == cur_names[0]:
            tmi.module_name = ""
        else:
            tmi.module_name = self.module_name

        return {'FINISHED'}
