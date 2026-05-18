import os

from functions.get_working_dir_abs import get_working_dir_abs


def get_target_dir(working_directory, file_path):
    working_dir_abs = get_working_dir_abs(working_directory)
    try:
        target_dir = os.path.normpath(os.path.join(working_dir_abs, file_path))
    except:
        return f"Error: Cannot get normalized path of {working_dir_abs}/{file_path}"

    return target_dir
