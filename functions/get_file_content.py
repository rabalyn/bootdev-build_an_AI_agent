import os

from google.genai import types
from config import config
from functions.get_target_dir import get_target_dir
from functions.is_permitted_directory import is_permitted_directory

MAX_CHARS = config["MAX_CHARS"]


def get_file_content(working_directory, file_path):
    if not is_permitted_directory(working_directory, file_path):
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'

    target_dir = get_target_dir(working_directory, file_path)
    try:
        if not os.path.isfile(target_dir):
            return f'Error: File not found or is not a regular file: "{target_dir}"'
    except:
        return f"Error: Cannot check if {target_dir} is a file"

    with open(target_dir, "r") as f:
        file_content_string = f.read(MAX_CHARS)

        # After reading the first MAX_CHARS...
        if f.read(1):
            file_content_string += (
                f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
            )

        return file_content_string


schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Get the content of a given file until a set MAX_CHARS limit, in case we are reading very big files.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path to get the content from, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)
