# ------------------------------------------------------------------------------- #
# IMPORTS
# ------------------------------------------------------------------------------- #

from bpy.types import Context, NodeSocket, UILayout, Node
from ..utils.ntree import PROCESS_SOCKET_ID, PROCESS_SOCKET_COLOR

# ------------------------------------------------------------------------------- #
# SOCKETS
# ------------------------------------------------------------------------------- #

class PYN_ProcessSocket(NodeSocket):
    bl_idname = PROCESS_SOCKET_ID
    bl_label = 'Process'


    def draw(self, context:Context, layout:UILayout, node:Node, text:str):
        layout.label(text=text)


    def draw_color(self, context:Context, node:Node):
        return PROCESS_SOCKET_COLOR
