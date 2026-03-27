import os

from google.genai import types

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes content to specific file, if file does not exist it creates it",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path to write content to, relative to the working directory",
            ),
            'content': types.Schema(
                type=types.Type.STRING,
                description="Content to write to file",
            )
        },
    ),
)

def write_file(work_dir, file_path, content):
    try:
        work_dir_abs = os.path.abspath(work_dir)
        target_file = os.path.normpath(os.path.join(work_dir_abs, file_path))
        valid_target_file = os.path.commonpath([work_dir_abs, target_file]) == work_dir_abs
        if not valid_target_file:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'

        if os.path.exists(target_file) and not os.path.isfile(target_file):
            print(f'Error: Cannot write to "{target_file}" as it is a directory')
            return f'Error: Cannot write to "{file_path}" as it is a directory'

        os.makedirs(os.path.dirname(target_file), exist_ok=True)

        print('opening file')
        with open(target_file, 'w') as file:
            file.write(content)
            return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'

    except Exception as e:
        return f'Error: {e}'
