import os

from functions.get_target_dir import get_target_dir
from functions.get_working_dir_abs import get_working_dir_abs


def is_permitted_directory(working_directory, file_path):
    target_dir = get_target_dir(working_directory, file_path)
    working_dir_abs = get_working_dir_abs(working_directory)
    valid_target_dir = None
    try:
        # Will be True or False
        valid_target_dir = (
            os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs
        )
    except:
        return False  # f"Error: Cannot check if target_dir is valid"

    if not valid_target_dir:
        return False

    return True
