# ------------------------------------------------------------------------------- #
# IMPORTS
# ------------------------------------------------------------------------------- #

from bpy.types import Node
from bpy.props import (
    BoolProperty,
    EnumProperty,
    StringProperty,
)
from ..utils.ntree import (
    NODE_TREE_ID,
    PROCESS_SOCKET_ID,
    VARIABLE_SOCKET_ID,
    back_trace_socket_inputs,
)
from ..utils.props import (
    create_uuid,
    get_uuid,
    set_uuid,
    get_var_name,
    set_var_name,
)

# ------------------------------------------------------------------------------- #
# PROPS
# ------------------------------------------------------------------------------- #

NODE_TYPE_OPTS = (
    ('NONE'    , "None"    , ""),
    ('VARIABLE', "Variable", ""), # Inputs
    ('PROCESS' , "Process" , ""), # Processors
    ('EVALUATE', "Evaluate", ""), # End Points
)

DATA_TYPE_OPTS = (
    ('NONE'  , "None"   , ""),
    ('BOOL'  , "Boolean", ""),
    ('INT'   , "Integer", ""),
    ('FLOAT' , "Float"  , ""),
    ('STRING', "String" , ""),
    ('VECTOR', "Vector" , ""),
    ('SCRIPT', "Script" , ""),
    ('OBJECT', "Object" , ""),
)

# ------------------------------------------------------------------------------- #
# CLASSES
# ------------------------------------------------------------------------------- #

class PYN_Node(Node):
    uuid : StringProperty(default="", get=get_uuid, set=set_uuid)
    # Type Def
    node_type : EnumProperty(items=NODE_TYPE_OPTS, default='NONE')
    data_type : EnumProperty(items=DATA_TYPE_OPTS, default='NONE')
    # Variable
    var_name : StringProperty(default="", get=get_var_name, set=set_var_name)
    var_data : BoolProperty(default=False)


    @classmethod
    def poll(cls, ntree):
        return ntree.bl_idname == NODE_TREE_ID


    def copy(self, node:None):
        self.uuid = create_uuid()

    # --- DATA --- #

    def init_node_data(self, node_type='NONE', data_type='NONE'):
        self.node_type = node_type
        self.data_type = data_type

    # --- ADD SOCKETS --- #

    def add_input_variable_socket(self):
        self.inputs.new(VARIABLE_SOCKET_ID, "Variable", identifier='VARIABLE', use_multi_input=True)


    def add_input_process_socket(self):
        self.inputs.new(PROCESS_SOCKET_ID, "Process", identifier='PROCESS', use_multi_input=False)


    def add_output_variable_socket(self):
        self.outputs.new(VARIABLE_SOCKET_ID, "Variable", identifier='VARIABLE', use_multi_input=False)


    def add_output_process_socket(self):
        self.outputs.new(PROCESS_SOCKET_ID, "Process", identifier='PROCESS', use_multi_input=False)

    # --- GET SOCKETS --- #

    def get_input_variable_socket(self):
        return self.inputs.get('VARIABLE')


    def get_input_process_socket(self):
        return self.inputs.get('PROCESS')


    def get_output_variable_socket(self):
        return self.outputs.get('VARIABLE')


    def get_output_process_socket(self):
        return self.outputs.get('PROCESS')

    # --- TRACE SOCKETS --- #

    def back_trace_input_variable_socket(self):
        socket = self.get_input_variable_socket()
        if not socket:
            return []
        nodes = back_trace_socket_inputs(socket)
        return nodes


    def back_trace_input_process_socket(self):
        socket = self.get_input_process_socket()
        if not socket:
            return []
        nodes = back_trace_socket_inputs(socket)
        return nodes

    # --- TRACE DATA --- #

    def get_input_variables(self, process_scripts=False):
        variables = {}
        nodes = self.back_trace_input_variable_socket()
        for node in nodes:
            name, value = node.get_output_variable(process_scripts)
            if name is not None and value is not None:
                variables[name] = value
        return variables


    def get_output_variable(self, process_scripts=False):
        if self.node_type == 'VARIABLE':
            if process_scripts and hasattr(self, 'process'):
                return self.process()
            return self.var_name, self.var_data
        return None, None
