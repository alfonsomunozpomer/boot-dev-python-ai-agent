import os
from textwrap import dedent
from google.genai.types import FunctionDeclaration, Schema, Type


def get_files_info(working_directory: str, directory: str = ".") -> str:
    """List files and directories with their information.

    Args:
        working_directory: The base working directory path.
        directory: The directory to list, relative to working_directory. Defaults to ".".

    Returns:
        A formatted string listing files with their size and type information,
        or an error message if the operation fails.

    Security:
        Prevents path traversal attacks by validating the target path is within
        the working directory.
    """
    absolute_path = os.path.abspath(os.path.join(working_directory, directory))

    if os.path.commonpath(
        [os.path.abspath(working_directory), absolute_path]
    ) != os.path.abspath(working_directory):
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

    if not os.path.isdir(absolute_path):
        return f'Error: "{directory}" is not a directory'

    try:
        return "\n".join(
            map(
                lambda dir_entry: _format_path_info(
                    os.path.join(absolute_path, dir_entry)
                ),
                os.listdir(absolute_path),
            )
        )
    except Exception as e:
        return f"Error: {str(e)}"


def _format_path_info(file_path: str) -> str:
    """Format file path information for display.

    Args:
        file_path: The full path to the file or directory.

    Returns:
        A formatted string with filename, size, and directory status.
    """
    return dedent(f"""\
                - {os.path.basename(file_path)}: 
                file_size={os.path.getsize(file_path)} bytes,
                is_dir={os.path.isdir(file_path)}""")


schema_get_files_info = FunctionDeclaration(
    name="get_files_info",
    description="Lists files in the specified directory along with their sizes, constrained to the working directory.",
    parameters=Schema(
        type=Type.OBJECT,
        properties={
            "directory": Schema(
                type=Type.STRING,
                default=".",
                description="The directory to list files from, relative to the working directory. If not provided, lists files in the working directory itself.",
            ),
        },
    ),
)
