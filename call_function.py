"""Function calling infrastructure for the AI agent.

This module manages the registration and execution of functions that the AI
agent can call. It provides a mapping between function names and their
implementations, along with schemas for the AI model.
"""

from google.genai.types import Tool, Part, Content, FunctionCall
from functions.get_files_info import get_files_info, schema_get_files_info
from functions.get_file_content import get_file_content, schema_get_file_content
from functions.write_file import write_file, schema_write_file
from functions.run_python_file import run_python_file, schema_run_python_file

available_functions = Tool(
    function_declarations=[
        schema_get_files_info,
        schema_get_file_content,
        schema_write_file,
        schema_run_python_file,
    ]
)

function_dict = {
    "get_files_info": get_files_info,
    "get_file_content": get_file_content,
    "write_file": write_file,
    "run_python_file": run_python_file,
}


def call_function(function_call_part: FunctionCall, verbose: bool = False) -> Content:
    """Execute a function call from the AI agent.

    Args:
        function_call_part: The function call object containing the function name
            and arguments.
        verbose: If True, print detailed information about the function call.

    Returns:
        A Content object containing the function response.

    Note:
        All functions are called with a hardcoded working_directory of "./calculator"
        for security purposes.
    """
    if verbose:
        print(f"Calling function: {function_call_part.name}({function_call_part.args})")
    else:
        print(f"Calling function: {function_call_part.name}")

    if function_call_part.name not in function_dict:
        return Content(
            role="tool",
            parts=[
                Part.from_function_response(
                    name=function_call_part.name,
                    response={"error": f"Unknown function: {function_call_part.name}"},
                )
            ],
        )

    working_directory = "./calculator"
    function_name = function_call_part.name
    function_result = function_dict[function_call_part.name](
        **function_call_part.args, working_directory=working_directory
    )

    return Content(
        role="tool",
        parts=[
            Part.from_function_response(
                name=function_name,
                response={"result": function_result},
            )
        ],
    )
