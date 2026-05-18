import os
import subprocess

from google.genai import types
from functions.get_target_dir import get_target_dir
from functions.get_working_dir_abs import get_working_dir_abs
from functions.is_permitted_directory import is_permitted_directory


def run_python_file(working_directory, file_path, args=None):
    if not is_permitted_directory(working_directory, file_path):
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

    target_dir = get_target_dir(working_directory, file_path)
    try:
        if not os.path.isfile(target_dir):
            return f'Error: "{file_path}" does not exist or is not a regular file'
    except:
        return f"Error: Cannot check if {target_dir} is a file"

    if len(file_path) < 4 or file_path[-3:] != ".py":
        return f'Error: "{file_path}" is not a Python file'

    absolute_file_path = get_working_dir_abs(working_directory)
    command = ["python", absolute_file_path + "/" + file_path]
    if args is not None:
        command.extend(args)

    completed_process = subprocess.run(
        command, text=True, capture_output=True, timeout=30
    )

    output_string = ""
    if completed_process.returncode != 0:
        output_string += f"Process exited with code {completed_process.returncode}\n"

    if completed_process.stdout is None and completed_process.stderr is None:
        output_string += f"No output produced.\n"

    else:
        if completed_process.stdout is not None:
            output_string += f"STDOUT: {completed_process.stdout}\n"
        if completed_process.stderr is not None:
            output_string += f"STDERR: {completed_process.stderr}\n"

    return output_string


schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Runs the given Python script at file_path with the optional passable args",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path to the Python script that needs to be executed, relative to the working directory (default is the working directory itself)",
            ),
            "args": types.Schema(
                type=types.Type.OBJECT,
                description="A list of optional arguments that can be passed to the script that has to be executed",
            ),
        },
    ),
)
