import os


def get_working_dir_abs(working_directory):
    working_dir_abs = None
    try:
        working_dir_abs = os.path.abspath(working_directory)
    except:
        return f"Error: Cannot get absolute path of {working_directory}"

    return working_dir_abs
