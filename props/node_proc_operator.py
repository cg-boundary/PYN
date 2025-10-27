# ------------------------------------------------------------------------------- #
# IMPORTS
# ------------------------------------------------------------------------------- #

import bpy
from bpy.types import Context, UILayout, PropertyGroup
from bpy.props import (
    BoolProperty,
    IntProperty,
    StringProperty,
    CollectionProperty,
)
from ..utils.modules import (
    check_bpy_ops_category_name,
    check_bpy_ops_operator_name,
    get_bpy_ops_category_and_operator_names_from_path
)

# ------------------------------------------------------------------------------- #
# PROPS
# ------------------------------------------------------------------------------- #

class PYN_PROPS_ProcOperatorProp(PropertyGroup):

    def search_enums(self, context, edit_text):
        if self.enums:
            return tuple(sorted(self.enums.split('-')))
        return tuple()

    identifier : StringProperty(default="")
    data_type  : StringProperty(default="")
    subtype    : StringProperty(default="")
    hidden     : BoolProperty(default=False)
    value      : StringProperty(default="")
    enums      : StringProperty(default="")
    enum       : StringProperty(default="", search=search_enums)


    def draw(self, context:Context, layout:UILayout):
        row = layout.row()
        row.alignment = 'LEFT'
        row.label(text=self.data_type)
        if self.subtype:
            row.label(text=self.subtype)
        row = layout.row()
        row.label(text=self.identifier)

        row = layout.row(align=True)
        if self.enum:
            row.prop(self, 'enum', text="")
        else:
            row.prop(self, 'value', text="")


class PYN_PROPS_ProcOperator(PropertyGroup):

    def get_op_path(self):
        return self.get('_op_path', 'bpy.ops')

    def set_op_path(self, value):
        category, op_name = get_bpy_ops_category_and_operator_names_from_path(value)
        valid = False
        self['_category'] = category
        self['_op_name'] = op_name
        if category and op_name:
            self['_op_path'] = f"bpy.ops.{category}.{op_name}"
            valid = True
        elif category:
            self['_op_path'] = f"bpy.ops.{category}"
        else:
            self['_op_path'] = f"bpy.ops"
        self.set_op_props(path_valid=valid)

    def get_category(self):
        return self.get('_category', '')

    def set_category(self, value):
        if check_bpy_ops_category_name(value):
            self['_category'] = value
        self.op_path = value

    def search_category(self, context, edit_text):
        return tuple(sorted(dir(bpy.ops)))

    def get_op_name(self):
        return self.get('_op_name', '')

    def set_op_name(self, value):
        if check_bpy_ops_operator_name(self.category, value):
            if self['_op_name'] != value:
                self['_op_name'] = value
        self.op_path = f"{self.category}.{value}"

    def search_op_name(self, context, edit_text):
        category = self.get('_category', '')
        if category and hasattr(bpy.ops, category):
            return tuple(dir(getattr(bpy.ops, category)))
        return tuple()

    show          : BoolProperty(default=False)
    show_visible  : BoolProperty(default=False)
    visible_count : IntProperty(default=0)
    hidden_count  : IntProperty(default=0)
    show_hidden   : BoolProperty(default=False)
    is_active     : BoolProperty(default=False)
    category      : StringProperty(default="", get=get_category, set=set_category, search=search_category)
    op_name       : StringProperty(default="", get=get_op_name, set=set_op_name, search=search_op_name)
    op_path       : StringProperty(default="bpy.ops", get=get_op_path, set=set_op_path)
    op_props      : CollectionProperty(type=PYN_PROPS_ProcOperatorProp)


    def set_op_props(self, path_valid=False):
        self.op_props.clear()
        self.visible_count = 0
        self.hidden_count = 0
        if not path_valid:
            return

        op = getattr(getattr(bpy.ops, self.get('_category')), self.get('_op_name'))
        rna = op.get_rna_type()
        for _prop in rna.properties.values():
            if _prop.is_readonly:
                if _prop.identifier == 'rna_type':
                    continue

            prop = self.op_props.add()
            prop.identifier = _prop.identifier
            prop.data_type = _prop.type
            prop.subtype = _prop.subtype if _prop.subtype != 'NONE' else ''
            prop.hidden = _prop.is_hidden
            if _prop.is_hidden:
                self.hidden_count += 1
            else:
                self.visible_count += 1

            if hasattr(_prop, 'is_array') and _prop.is_array:
                dims = tuple(d for d in _prop.array_dimensions if d)
                arr = tuple(_prop.default_array)
                reshape = lambda seq, dims: tuple(seq) if len(dims) == 1 else tuple(
                    reshape(seq[i*len(seq)//dims[0]:(i+1)*len(seq)//dims[0]], dims[1:]) for i in range(dims[0])
                )
                prop.value = str(reshape(arr, dims))
            else:
                prop.value = str(_prop.default)

            if hasattr(_prop, 'enum_items') and _prop.enum_items:
                prop.enum = _prop.default
                prop.enums = '-'.join(_prop.enum_items.keys())


    def get_execute_string(self):
        if not self.is_active or not self.op_name:
            return ""
        string = f"{self.op_path}("
        for i, prop in enumerate(self.op_props):
            value = None
            if prop.data_type == 'STRING':
                value = f"'{prop.value}'"
            elif prop.data_type == 'ENUM':
                value = f"'{prop.enum}'"
            else:
                value = prop.value

            if value is not None:
                end = ", " if i < len(self.op_props) - 1 else ""
                string += f"{prop.identifier}={value}{end}"
        string += ")"
        return string


    def draw(self, context:Context, layout:UILayout, index:int, uuid:str):
        row = layout.row(align=True)
        row.prop(self, 'is_active', text="")

        text = self.op_name if self.op_name else "- Not Set -"
        draw_pyn_operator(row, text=text, icon='NONE', operation='SHOW_EXE_STRING', index=index)
        draw_pyn_operator(row, text="", icon='TRASH', operation='DEL_ENTRY', index=index)

        row.prop(self, 'show', text="", icon='DOWNARROW_HLT' if self.show else 'RIGHTARROW')
        if self.show:
            row = layout.row(align=True)
            row.prop(self, 'category', text="")

            draw_pyn_operator(row, text="", icon='RESTRICT_SELECT_OFF', operation='SEL_CATEGORY', uuid=uuid, index=index)

            row = layout.row(align=True)
            row.prop(self, 'op_name', text="")

            draw_pyn_operator(row, text="", icon='RESTRICT_SELECT_OFF', operation='SEL_OPERATOR', uuid=uuid, index=index)

            row = layout.row()
            row.prop(self, 'op_path', text="")

            if self.op_name:
                if self.visible_count:
                    row = layout.row()
                    row.prop(self, 'show_visible', text=f"Visible Properties - {self.visible_count}", icon='DOWNARROW_HLT' if self.show_visible else 'RIGHTARROW')
                    if self.show_visible:
                        sub = layout.box()
                        for prop in self.op_props:
                            if not prop.hidden:
                                prop.draw(context, sub)
                if self.hidden_count:
                    row = layout.row()
                    row.prop(self, 'show_hidden', text=f"Hidden Properties - {self.hidden_count}", icon='DOWNARROW_HLT' if self.show_hidden else 'RIGHTARROW')
                    if self.show_hidden:
                        sub = layout.box()
                        for prop in self.op_props:
                            if prop.hidden:
                                prop.draw(context, sub)


class PYN_PROPS_ProcOperators(PropertyGroup):
    show    : BoolProperty(default=False)
    uuid    : StringProperty(default="")
    index   : IntProperty(default=0)
    entries : CollectionProperty(type=PYN_PROPS_ProcOperator)


    def add_entry(self):
        self.index = len(self.entries)
        entry = self.entries.add()
        return entry


    def del_entry(self):
        if self.entries and self.index < len(self.entries) and self.index >= 0:
            self.entries.remove(self.index)


    def get_entry(self):
        if self.entries and self.index < len(self.entries) and self.index >= 0:
            return self.entries[self.index]
        return None


    def get_execute_strings(self):
        strings = []
        for entry in self.entries:
            string = entry.get_execute_string()
            if string:
                strings.append(string)
        return strings


    def draw(self, context:Context, layout:UILayout):
        box = layout.box()
        row = box.row(align=True)
        row.label(text="Ops")
        row.label(text=str(len(self.entries)))
        row.alert = False if self.entries else True

        draw_pyn_operator(row, text="Add", icon='NONE', operation='ADD_ENTRY', uuid=self.uuid)

        row.alert = False if any(entry.op_name for entry in self.entries) else True
        row.prop(self, 'show', text="", icon='DOWNARROW_HLT' if self.show else 'RIGHTARROW')
        if self.show:
            for index, entry in enumerate(self.entries):
                entry.draw(context, box, index, self.uuid)

# ------------------------------------------------------------------------------- #
# UTILS
# ------------------------------------------------------------------------------- #

def draw_pyn_operator(row, text="", icon='NONE', operation='', uuid='', index=-1):
    props = row.operator('pyn.node_process_operator', text=text, icon=icon)
    props.operation = operation
    props.uuid = uuid
    props.index = index
