# ------------------------------------------------------------------------------- #
# IMPORTS
# ------------------------------------------------------------------------------- #

from bpy.types import Context, UILayout, PropertyGroup
from bpy.props import EnumProperty, StringProperty
from types import ModuleType
from ..utils import modules

# ------------------------------------------------------------------------------- #
# CACHE
# ------------------------------------------------------------------------------- #

CACHED_LOOKUP = dict()

# ------------------------------------------------------------------------------- #
# PROPS
# ------------------------------------------------------------------------------- #

CAT_OPTS = (
    ('BPY' , "BPY Modules"     , ""),
    ('STD' , "Standard Library", ""),
    ('MATH', "Math Modules"    , ""),
    ('ALL' , "All Modules"     , ""),
)


def update_cached_lookup(self, context):
    global CACHED_LOOKUP
    CACHED_LOOKUP.clear()
    if self.category == 'ALL':
        names = modules.get_public_root_module_names()
        CACHED_LOOKUP = {n : dict() for n in names}
    elif self.category == 'BPY':
        names = modules.get_blender_module_names(standard=True)
        CACHED_LOOKUP = {n : dict() for n in names}
    elif self.category == 'STD':
        names = modules.get_standard_library_module_names()
        CACHED_LOOKUP = {n : dict() for n in names}
    elif self.category == 'MATH':
        names = modules.get_math_module_names()
        CACHED_LOOKUP = {n : dict() for n in names}


class PYN_PROPS_TextModuleImporter(PropertyGroup):
    category : EnumProperty(name="Category", items=CAT_OPTS, default='BPY', update=update_cached_lookup)
    module_name : StringProperty(default="")


    def draw_modules(self, context:Context, layout:UILayout):
        row = layout.row()
        row.prop(self, 'category', text="", expand=False)

        if not CACHED_LOOKUP:
            update_cached_lookup(self, None)

        # Expanded Modules
        selected = self.module_name.split('.')
        root = selected[0]

        # Root
        for name in CACHED_LOOKUP.keys():
            box = layout.box()

            row = box.row()
            props = row.operator('pyn.text_module_importer', text=name)
            props.module_name = name

            expand = bool(name == root)

            icon = 'DOWNARROW_HLT' if expand else 'RIGHTARROW'
            row.active_default = expand

            props = row.operator('pyn.text_module_inspector', text="", icon=icon)
            props.module_name = name

            if expand:
                module = modules.get_module_from_name(name)
                if module:
                    self.draw_module_expanded(box, name, module)


    def draw_module_expanded(self, layout:UILayout, module_name:str, module:ModuleType):
        # Modules
        sub_names = modules.get_submodules_names_from_module(module)
        if sub_names:
            box = layout.box()
            row = box.row()
            row.label(text="Sub Modules")
            for sub_name in sub_names:
                mod_path = f"{module_name}.{sub_name}"
                row = box.row()
                # Importer
                props = row.operator('pyn.text_module_importer', text=sub_name)
                props.module_name = mod_path
                # Expanded
                expand = bool(mod_path in self.module_name)
                icon = 'DOWNARROW_HLT' if expand else 'RIGHTARROW'
                row.active_default = expand
                # Expander
                props = row.operator('pyn.text_module_inspector', text="", icon=icon)
                props.module_name = mod_path
                # Nested
                if expand:
                    sub_module = modules.get_module_from_name(mod_path)
                    if sub_module:
                        self.draw_module_expanded(box, mod_path, sub_module)

        # Attrs
        sub_names = modules.get_attribute_names_from_module(module)
        if sub_names:
            box = layout.box()
            row = box.row()
            row.label(text="Module Attributes")
            for sub_name in sub_names:
                row = box.row()
                # Importer
                props = row.operator('pyn.text_module_importer', text=sub_name)
                props.module_name = f"{module_name}.{sub_name}"
