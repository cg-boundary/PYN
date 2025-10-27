# ------------------------------------------------------------------------------- #
# IMPORTS
# ------------------------------------------------------------------------------- #

from bpy.types import Context, NodeSocket, UILayout, Node
from ..utils.ntree import VARIABLE_SOCKET_ID, VARIABLE_SOCKET_COLOR

# ------------------------------------------------------------------------------- #
# SOCKETS
# ------------------------------------------------------------------------------- #

class PYN_VariableSocket(NodeSocket):
    bl_idname = VARIABLE_SOCKET_ID
    bl_label = 'Variable'


    def draw(self, context:Context, layout:UILayout, node:Node, text:str):
        layout.label(text=text)


    def draw_color(self, context:Context, node:Node):
        return VARIABLE_SOCKET_COLOR
