# ------------------------------------------------------------------------------- #
# IMPORTS
# ------------------------------------------------------------------------------- #

import bpy
from bpy.props import StringProperty, IntProperty
from ..utils.ntree import get_node_by_uuid
from ..utils.modules import get_bpy_ops_category_names, get_bpy_ops_operator_names
from ..graph.node_proc_operator import PYN_OperatorProcessNode

# ------------------------------------------------------------------------------- #
# POPUP
# ------------------------------------------------------------------------------- #

def draw_execute_string(self, context):
    layout = self.layout
    node = context.node
    entry = node.ops.get_entry()
    if entry is not None:
        if not entry.is_active:
            row = layout.row()
            row.label(text="Inactive!")
        else:
            string = entry.get_execute_string()
            row = layout.row()
            if string:
                row.label(text=string)
            else:
                row.label(text="Invalid")


def draw_select_operator_categories(self, context):
    layout = self.layout
    node = context.node
    names = get_bpy_ops_category_names()
    flow = layout.column_flow(columns=4)
    for name in names:
        props = flow.operator('pyn.node_process_operator', text=name)
        props.operation = 'SET_CATEGORY'
        props.uuid = node.uuid
        props.index = node.ops.index
        props.value = name


def draw_select_operator(self, context):
    layout = self.layout
    node = context.node
    entry = node.ops.get_entry()
    if entry is not None:
        names = get_bpy_ops_operator_names(entry.category)
        if not names:
            row = layout.row()
            row.label(text="Category not set")
            return
        flow = layout.column_flow(columns=4)
        for name in names:
            props = flow.operator('pyn.node_process_operator', text=name)
            props.operation = 'SET_OPERATOR'
            props.uuid = node.uuid
            props.index = node.ops.index
            props.value = name

# ------------------------------------------------------------------------------- #
# OPERATOR
# ------------------------------------------------------------------------------- #

class PYN_OT_NodeProcessOperator(bpy.types.Operator):
    '''Node Process Operator'''
    bl_label = "Node Process Operator"
    bl_idname = 'pyn.node_process_operator'
    bl_options = {'REGISTER', 'UNDO', 'INTERNAL'}
    operation : StringProperty(default="", options={'SKIP_SAVE'})
    uuid  : StringProperty(default="", options={'SKIP_SAVE'})
    index : IntProperty(default=-1, options={'SKIP_SAVE'})
    value : StringProperty(default="", options={'SKIP_SAVE'})

    @classmethod
    def poll(cls, context):
        return True


    def execute(self, context):
        node, entry = self.get_node_and_entry(context)

        if self.operation == 'ADD_ENTRY':
            if node:
                node.ops.add_entry()
                return {'FINISHED'}

        if self.operation == 'DEL_ENTRY':
            if node and entry:
                node.ops.del_entry()
                return {'FINISHED'}

        if self.operation == 'SHOW_EXE_STRING':
            if node and entry:
                context.window_manager.popup_menu(draw_execute_string, title="Execute String", icon='BLENDER')
                return {'INTERFACE'}

        if self.operation == 'SEL_CATEGORY':
            if node and entry:
                context.window_manager.popup_menu(draw_select_operator_categories, title="Categories", icon='BLENDER')
                return {'INTERFACE'}

        if self.operation == 'SEL_OPERATOR':
            if node and entry:
                context.window_manager.popup_menu(draw_select_operator, title="Operators", icon='BLENDER')
                return {'INTERFACE'}

        if self.operation == 'SET_CATEGORY':
            if node and entry:
                entry.category = self.value
                return {'FINISHED'}

        if self.operation == 'SET_OPERATOR':
            if node and entry:
                entry.op_name = self.value
                return {'FINISHED'}

        return {'CANCELLED'}


    def get_node_and_entry(self, context):
        node = get_node_by_uuid(self.uuid)
        if node is None:
            if hasattr(context, 'node'):
                if isinstance(context.node, PYN_OperatorProcessNode):
                    node = context.node
        entry = None
        if node is not None:
            if self.index >= 0:
                node.ops.index = self.index
            entry = node.ops.get_entry()
        return node, entry
