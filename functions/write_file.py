import os

from google.genai import types
from functions.get_target_dir import get_target_dir
from functions.is_permitted_directory import is_permitted_directory


def write_file(working_directory, file_path, content):
    if not is_permitted_directory(working_directory, file_path):
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'

    if os.path.isdir(file_path):
        return f'Error: Cannot write to "{file_path}" as it is a directory'

    try:
        os.makedirs(working_directory, exist_ok=True)
    except:
        return f"Error: Cannot create dirs to {file_path}"

    target = get_target_dir(working_directory, file_path)
    with open(target, "w") as f:
        try:
            f.write(content)
            return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
        except:
            return f"Error: Cannot write {content}"


schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Write the given content to the specified file_path, that is also given.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path to get the content from, relative to the working directory (default is the working directory itself)",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="The content that needs to be written to the file",
            ),
        },
    ),
)
