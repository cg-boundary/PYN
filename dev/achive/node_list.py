# ------------------------------------------------------------------------------- #
# IMPORTS
# ------------------------------------------------------------------------------- #

import bpy
from bpy.types import Context, UILayout, UIList

# ------------------------------------------------------------------------------- #
# LIST
# ------------------------------------------------------------------------------- #

class PYN_UL_NodeList(UIList):
    bl_idname = 'PYN_UL_NodeList'


    def draw_item(self, context:Context, layout:UILayout, data, item, icon, active_data, active_propname, index):
        self.use_filter_invert = False
        self.use_filter_sort_alpha = False
        layout.prop(item, 'entry', text='', emboss=False, icon_value=icon)


    def filter_items(self, context, data, propname):
        items = getattr(data, propname)
        filtered = [self.bitflag_filter_item] * len(items)
        ordered = []

        search = self.filter_name.lower()
        if search:
            for i, it in enumerate(items):
                if search not in it.entry.lower():
                    filtered[i] &= ~self.bitflag_filter_item
        return filtered, ordered
