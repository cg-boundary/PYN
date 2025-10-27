# ------------------------------------------------------------------------------- #
# IMPORTS
# ------------------------------------------------------------------------------- #

import bpy
from bpy.types import Context, Node, UILayout
from bpy.props import BoolProperty, EnumProperty
import traceback
from ..utils.maths import remap_value, clamp_value
from .node_base import PYN_Node

# ------------------------------------------------------------------------------- #
# DEFINES
# ------------------------------------------------------------------------------- #

validate = lambda attr: not attr.startswith('_') and isinstance(getattr(bpy.app.handlers, attr), list)
CALLBACKS_MAP = {attr.upper() : getattr(bpy.app.handlers, attr) for attr in dir(bpy.app.handlers) if validate(attr)}
CALLBACK_OPTS = tuple([('NONE', 'None', '')] + [(attr.upper(), attr.replace('_', ' ').title(), '') for attr in CALLBACKS_MAP.keys()])

# ------------------------------------------------------------------------------- #
# GLOBAL
# ------------------------------------------------------------------------------- #

ENTRIES = []


class Entry:
    def __init__(self, node:Node, handler_list:list):
        self.tree_uuid = node.id_data.uuid
        self.node_uuid = node.uuid
        self.handler_list = handler_list
        if isinstance(self.handler_list, list):
            self.handler_list.append(self.callback)


    def get_node(self):
        for tree in bpy.data.node_groups:
            if tree.bl_idname == 'PYN_NodeTree' and tree.uuid == self.tree_uuid:
                for node in tree.nodes:
                    if node.bl_idname == 'PYN_RegisterGraphNode' and node.uuid == self.node_uuid:
                        return node
        return None


    def callback(self, *args):
        try:
            node = self.get_node()
            if isinstance(node, Node):
                node.process()
            else:
                self.unregister()
        except Exception as e:
            self.unregister()
            traceback.print_exc()


    def unregister(self):
        try:
            if isinstance(self.handler_list, list):
                if self.callback in self.handler_list:
                    self.handler_list.remove(self.callback)
            if self in ENTRIES:
                ENTRIES.remove(self)
        except Exception as e:
            traceback.print_exc()


def get_entry(uuid:str):
    for entry in ENTRIES:
        if isinstance(entry, Entry):
            if entry.node_uuid == uuid:
                return entry
    return None


def add_entry(node:Node, uuid:str, callback_type:str):
    handler_list = CALLBACKS_MAP.get(callback_type, None)
    if isinstance(handler_list, list):
        entry = Entry(node, handler_list)
        ENTRIES.append(entry)
        return True
    return False


def del_entry(uuid:str):
    for entry in ENTRIES[:]:
        if isinstance(entry, Entry):
            if entry.node_uuid == uuid:
                entry.unregister()


def unregister_all_entries():
    global ENTRIES
    for entry in ENTRIES[:]:
        if isinstance(entry, Entry):
            entry.unregister()
    ENTRIES = []

# ------------------------------------------------------------------------------- #
# PROPS
# ------------------------------------------------------------------------------- #

def get_callback_trigger(self):
    value = self.get('_callback_trigger', None)
    if value is None:
        return False
    return value


def set_callback_trigger(self, value):
    self['_callback_trigger'] = value


def update_callback_trigger(self, context):
    self['_callback_trigger'] = False
    if get_entry(self.uuid) is not None:
        del_entry(self.uuid)
    else:
        if add_entry(context.node, self.uuid, self.callback_type):
            self['_callback_trigger'] = True


def update_callback_type(self, context):
    del_entry(self.uuid)
    set_callback_trigger(self, value=False)

# ------------------------------------------------------------------------------- #
# NODE
# ------------------------------------------------------------------------------- #

class PYN_HandlersEvaluateNode(PYN_Node):
    bl_idname = 'PYN_HandlersEvaluateNode'
    bl_label = 'Handlers Evaluate'
    bl_icon = 'EXPERIMENTAL'
    bl_width_min = 230
    bl_width_default = 230
    callback_trigger : BoolProperty(default=False, get=get_callback_trigger, set=set_callback_trigger, update=update_callback_trigger)
    callback_type : EnumProperty(name="Callback Type", items=CALLBACK_OPTS, default='NONE', update=update_callback_type)
    show_scene_settings : BoolProperty(name="Show Scene Settings", default=False)


    def init(self, context):
        # Data
        self.init_node_data(node_type='EVALUATE', data_type='NONE')
        # Inputs
        self.add_input_process_socket()


    def copy(self, node):
        super().copy(node)
        self['callback_type'] = 0


    def free(self):
        del_entry(self.uuid)


    def draw_buttons(self, context:Context, layout:UILayout):
        # Callback
        box = layout.box()
        row = box.row(align=True)
        row.prop(self, 'callback_trigger', text="", icon='GHOST_ENABLED' if self.callback_trigger else 'GHOST_DISABLED')
        row.prop(self, 'callback_type', text="")
        # Scene
        box = layout.box()
        row = box.row(align=True)
        row.label(text="Scene Settings")
        # Show
        row.prop(self, 'show_scene_settings', text="", icon='DOWNARROW_HLT' if self.show_scene_settings else 'RIGHTARROW')
        # Show
        if self.show_scene_settings:
            sub = box.box()
            self.draw_scene_settings(context, sub)


    def draw_scene_settings(self, context:Context, layout):
        # Scene
        scene = context.scene
        render = scene.render
        # Name
        row = layout.row(align=True)
        row.label(text=context.scene.name)
        # Lock
        row = layout.row(align=True)
        row.label(text="Lock Interface")
        row.alert = not render.use_lock_interface
        row.prop(render, 'use_lock_interface', text="")
        # Time
        row = layout.row(align=True)
        row.operator('screen.frame_jump', icon='REW', text="").end = False
        row.operator('screen.animation_play', icon='PAUSE' if context.screen.is_animation_playing else 'PLAY', text="")
        row.operator('screen.frame_jump', icon='FF', text="").end = True
        clamped = clamp_value(scene.frame_current, scene.frame_start, scene.frame_end)
        factor = remap_value(clamped, scene.frame_start, scene.frame_end, 0, 1)
        row.progress(text=str(clamped), factor=factor, type='BAR')
        # Current
        row = layout.row(align=True)
        row.label(text="Frame Current")
        row.prop(scene, 'frame_current', text="")
        # Start
        row = layout.row(align=True)
        row.label(text="Frame Start")
        row.prop(scene, 'frame_start', text="")
        # End
        row = layout.row(align=True)
        row.label(text="Frame End")
        row.prop(scene, 'frame_end', text="")
        # FPS
        row = layout.row(align=True)
        row.label(text="FPS")
        row.prop(render, 'fps', text="")
        # Base
        row = layout.row(align=True)
        row.label(text="FPS Base")
        row.prop(render, 'fps_base', text="")


    def process(self):
        nodes = self.back_trace_input_process_socket()
        nodes.reverse()
        for node in nodes:
            if node.node_type == 'PROCESS':
                valid = node.process()
                if not valid:
                    return False
        return True

# ------------------------------------------------------------------------------- #
# REGISTER
# ------------------------------------------------------------------------------- #

def register():
    unregister()
    bpy.app.handlers.load_post.append(unregister_all_entries)


def unregister():
    unregister_all_entries()
    if unregister_all_entries in bpy.app.handlers.load_post:
        bpy.app.handlers.load_post.remove(unregister_all_entries)
