import os

from google.genai import types

from functions.get_target_dir import get_target_dir
from functions.is_permitted_directory import is_permitted_directory


def get_files_info(working_directory, directory="."):
    if not is_permitted_directory(working_directory, directory):
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

    try:
        if not os.path.isdir(working_directory):
            return f'Error: "{directory}" is not a directory'
    except:
        return f"Error: Cannot check if {working_directory} is a directory"

    target_dir = get_target_dir(working_directory, directory)
    result = ""
    for item in os.listdir(target_dir):
        is_dir = None
        file_size = None
        abs_item = os.path.join(target_dir, item)
        try:
            is_dir = os.path.isdir(abs_item)
        except:
            return f"Error: Cannot check if {abs_item} is a directory"

        try:
            file_size = os.path.getsize(abs_item)
        except:
            return f"Error: Cannot get file size of {abs_item}"

        result += f"  - {item}: file_size={file_size}, is_dir={is_dir}\n"

    return result


schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)
