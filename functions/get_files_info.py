import os

from google.genai import types

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory_path": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)

def get_files_info(work_dir, directory_path="."):
    try:
        work_dir_abs = os.path.abspath(work_dir)
        target_dir = os.path.normpath(os.path.join(work_dir_abs, directory_path))
        valid_target_dir = os.path.commonpath([work_dir_abs, target_dir]) == work_dir_abs
        if not valid_target_dir:
            return f'Error: Cannot list "{dir}" as it is outside the permitted working directory'

        if not os.path.isdir(target_dir):
            return f'Error: "{dir}" is not a directory'

        result = ''
        target_content = os.listdir(target_dir)
        for item in target_content:
            item_path = os.path.join(target_dir, item)
            result += f'- {item}: file_size={os.path.getsize(item_path)} bytes, is_dir={os.path.isdir(item_path)}\n'

        return result
    except Exception as e:
        return f'Error: {e}'