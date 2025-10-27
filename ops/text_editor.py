# ------------------------------------------------------------------------------- #
# IMPORTS
# ------------------------------------------------------------------------------- #

import bpy
from bpy.types import (
    Context,
    Event,
    Operator,
    Text,
    SpaceTextEditor,
)
from mathutils import Vector
from ..utils.event import (
    mouse_vector_from_window,
    mouse_vector_from_region,
)
from ..utils.font import (
    Msgs,
    draw_text,
)
from ..utils.handlers import (
    SPACE_TYPES,
    REGION_TYPES,
    DRAW_TYPES,
    ShaderHandler,
    LoadPreHandler,
)
from ..utils.screen import (
    point_within_region,
    tag_area_for_redraw,
    tag_all_areas_of_type_for_redraw,
)
from ..utils.text import (
    poll_text_editor,
    get_text_block_from_active_space,
)

# ------------------------------------------------------------------------------- #
# INSTANCES
# ------------------------------------------------------------------------------- #

EDITORS = dict()

def text_editor_is_active(context:Context):
    if isinstance(context, Context):
        if context.space_data.as_pointer() in EDITORS:
            return True
    return False


def space_pointer_is_gone(sptr:int):
    for window in bpy.context.window_manager.windows:
        for area in window.screen.areas:
            if area.type == 'TEXT_EDITOR':
                for space in area.spaces:
                    if sptr == space.as_pointer():
                        return True
    return False

# ------------------------------------------------------------------------------- #
# HANDLES
# ------------------------------------------------------------------------------- #

def remove_on_load_pre(*args):
    for editor in list(EDITORS.values()):
        if isinstance(editor, Editor):
            editor.close()
    EDITORS.clear()

LOADER = LoadPreHandler.add(cbfunc=remove_on_load_pre, cbargs=tuple())

# ------------------------------------------------------------------------------- #
# OPERATOR
# ------------------------------------------------------------------------------- #

class PYN_OT_TextEditor(Operator):
    '''Text Editor'''
    bl_label = "Text Editor"
    bl_idname = 'pyn.text_editor'
    bl_options = {'REGISTER', 'UNDO', 'INTERNAL'}

    @classmethod
    def poll(cls, context:Context):
        return poll_text_editor(context)


    def invoke(self, context:Context, event:Event):
        # Instance
        pointer = context.space_data.as_pointer()
        if pointer in EDITORS:
            editor = EDITORS[pointer]
            if isinstance(editor, Editor):
                editor.close()
            return {'CANCELLED'}
        # Editor
        self.editor = Editor(context)
        if not self.editor.running:
            return {'CANCELLED'}
        # Modal
        context.window_manager.modal_handler_add(self)
        # Areas
        tag_all_areas_of_type_for_redraw()
        # Running
        return {'RUNNING_MODAL'}


    def modal(self, context:Context, event:Event):
        # Editor
        self.editor.update(context, event)
        # State
        if not self.editor.running:
            return self.close(context)
        # Area
        tag_area_for_redraw(context)
        # Running
        return {'PASS_THROUGH'}


    def close(self, context:Context):
        # Editor
        self.editor.close()
        # Areas
        tag_all_areas_of_type_for_redraw()
        # Done
        return {'FINISHED'}


    def cancel(self, context:Context):
        self.editor.close()

# ------------------------------------------------------------------------------- #
# EDITOR
# ------------------------------------------------------------------------------- #

class Editor:
    def __init__(self, context:Context):
        # State
        self.running = False
        # Pointers
        self.space = context.space_data
        self.pointer  = context.space_data.as_pointer()
        # Handles
        self.draw_handle = None
        # Event
        self.key = ''
        self.press = ''
        self.mouse_window = Vector((0,0))
        self.mouse_region = Vector((0,0))
        self.mouse_in_region = False
        # Msgs
        self.msgs = Msgs(size=12, padding=10, color_a=(1.0, 1.0, 1.0, 1.0), color_b=(0.7, 0.7, 0.7, 1.0))
        # Setup
        self.setup(context)


    def setup(self, context):
        # State
        self.running = False
        # Instance
        if self.pointer in EDITORS:
            editor = EDITORS[self.pointer]
            if isinstance(editor, Editor):
                return
        # Handles
        self.draw_handle = ShaderHandler.add(
            cbfunc=self.draw_post_pixel,
            cbargs=(context,),
            space=SPACE_TYPES.TEXT_EDITOR,
            regtype=REGION_TYPES.WINDOW,
            drawtype=DRAW_TYPES.POST_PIXEL)
        if self.draw_handle:
            self.running = True
        # State
        if self.running:
            EDITORS[self.pointer] = self


    def close(self):
        # State
        self.running = False
        # Handle
        if self.draw_handle:
            self.draw_handle.remove()
        self.draw_handle = None
        if self.pointer in EDITORS:
            del EDITORS[self.pointer]


    def update(self, context:Context, event:Event):
        if not space_pointer_is_gone(self.pointer):
            self.running = False
            return
        # Msgs
        self.msgs.clear()
        # Event
        self.key = event.type
        self.press = event.value
        self.mouse_window = mouse_vector_from_window(event)
        self.mouse_region = mouse_vector_from_region(event)
        self.mouse_in_region = point_within_region(self.mouse_window, context.region)
        if not self.mouse_in_region:
            return
        # Text
        text = get_text_block_from_active_space(context)
        if not isinstance(text, Text):
            return
        # Msgs
        self.msgs.add(text.name, text.current_line.body)


    def draw_post_pixel(self, context):
        # State
        if not self.running:
            return
        # Space
        if self.pointer != context.space_data.as_pointer():
            return
        # Region
        if not self.mouse_in_region:
            draw_text("Out of Region", 10, 10, 12, (0.5, 0.5, 0.5, 1.0))
            return
        # Msgs
        self.msgs.draw(x=15, y=15, reverse=False)
