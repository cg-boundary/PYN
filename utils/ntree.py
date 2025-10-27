# ------------------------------------------------------------------------------- #
# IMPORTS
# ------------------------------------------------------------------------------- #

import bpy
from bpy.types import Context, Node, NodeTree, NodeSocket, NodeLink
import traceback
from collections import deque

# ------------------------------------------------------------------------------- #
# CONSTANTS
# ------------------------------------------------------------------------------- #

NODE_TREE_ID = 'PYN_NodeTree'

VARIABLE_SOCKET_ID = 'PYN_VariableSocket'
VARIABLE_SOCKET_COLOR = (0.0, 0.5, 1.0, 1.0)

PROCESS_SOCKET_ID = 'PYN_ProcessSocket'
PROCESS_SOCKET_COLOR = (0.0, 1.0, 0.0, 1.0)

# ------------------------------------------------------------------------------- #
# POLLS
# ------------------------------------------------------------------------------- #

def poll_for_node_editor(context:Context):
    space = context.space_data
    if space and space.type == 'NODE_EDITOR':
        if space.tree_type == NODE_TREE_ID:
            return True
    return False


def poll_for_node_editor_and_tree(context:Context):
    space = context.space_data
    if space and space.type == 'NODE_EDITOR':
        if space.tree_type == NODE_TREE_ID and space.edit_tree:
            return True
    return False


def poll_for_node_editor_and_tree_and_node(context:Context):
    space = context.space_data
    if space and space.type == 'NODE_EDITOR':
        if space.tree_type == NODE_TREE_ID and space.edit_tree:
            if hasattr(context, 'node') and context.node:
                return True
    return False

# ------------------------------------------------------------------------------- #
# FUNCTIONS
# ------------------------------------------------------------------------------- #

def back_trace_socket_inputs(socket:NodeSocket):
    if not isinstance(socket, NodeSocket) or not socket.is_linked:
        return []
    identifier = socket.identifier
    visited = set()
    results = []
    que = deque(socket.links)
    while que:
        link = que.popleft()
        from_node = link.from_node
        if from_node in visited:
            continue
        visited.add(from_node)
        if from_node.type == 'REROUTE':
            socket = from_node.inputs.get('Input')
            if socket and socket.is_linked:
                que.appendleft(socket.links[0])
            continue
        else:
            results.append(from_node)
            socket = from_node.inputs.get(identifier)
            if socket and socket.is_linked:
                que.extend(socket.links)
    return results


def create_node(tree:NodeTree, node:Node, location=(0,0)):
    if isinstance(tree, NodeTree) and issubclass(node, Node):
        try:
            tree_node = tree.nodes.new(node.bl_idname)
            if isinstance(tree_node, Node):
                tree_node.location = location
                return tree_node
        except Exception as e:
            traceback.print_exc()
    return None


def link_process_sockets(tree:NodeTree, outbound:Node, inbound:Node):
    if isinstance(tree, NodeTree) and isinstance(outbound, Node) and isinstance(inbound, Node):
        try:
            socket_out = outbound.get_output_process_socket()
            if isinstance(socket_out, NodeSocket):
                socket_in = inbound.get_input_process_socket()
                if isinstance(socket_in, NodeSocket):
                    link = tree.links.new(socket_out, socket_in)
                    if isinstance(link, NodeLink):
                        return link
        except Exception as e:
            traceback.print_exc()
    return None


def link_variable_sockets(tree:NodeTree, outbound:Node, inbound:Node):
    if isinstance(tree, NodeTree) and isinstance(outbound, Node) and isinstance(inbound, Node):
        try:
            socket_out = outbound.get_output_variable_socket()
            if isinstance(socket_out, NodeSocket):
                socket_in = inbound.get_input_variable_socket()
                if isinstance(socket_in, NodeSocket):
                    link = tree.links.new(socket_out, socket_in)
                    if isinstance(link, NodeLink):
                        return link
        except Exception as e:
            traceback.print_exc()
    return None


def get_tree_by_uuid(uuid:str):
    if isinstance(uuid, str) and uuid:
        for tree in bpy.data.node_groups:
            if tree.bl_idname == NODE_TREE_ID:
                if tree.uuid == uuid:
                    return tree
    return None


def get_node_by_uuid(uuid:str):
    if isinstance(uuid, str) and uuid:
        for tree in bpy.data.node_groups:
            if tree.bl_idname == NODE_TREE_ID:
                for node in tree.nodes:
                    if node.uuid == uuid:
                        return node
    return None
