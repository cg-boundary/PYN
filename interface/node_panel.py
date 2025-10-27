# ------------------------------------------------------------------------------- #
# IMPORTS
# ------------------------------------------------------------------------------- #

import bpy
from ..utils.ntree import poll_for_node_editor_and_tree

# ------------------------------------------------------------------------------- #
# BASE
# ------------------------------------------------------------------------------- #

class PYN_NodePanel(bpy.types.Panel):
    bl_label = 'PYN_NodePanel'
    bl_space_type = 'NODE_EDITOR'
    bl_region_type = 'UI'
    bl_category = "PYN"
    bl_options = {'DEFAULT_CLOSED'}

    @classmethod
    def poll(cls, context):
        return poll_for_node_editor_and_tree(context)

# ------------------------------------------------------------------------------- #
# PANELS
# ------------------------------------------------------------------------------- #

class PYN_PT_NodeOperators(PYN_NodePanel):
    bl_label = "Operators"
    bl_options = {'HEADER_LAYOUT_EXPAND'}

    def draw(self, context):
        layout = self.layout
        box = layout.box()
        row = box.row()
        row.operator('pyn.node_add_all', text="Node Add All")
        row = box.row()
        row.operator('pyn.node_add_setup', text="Node Add Setup")
