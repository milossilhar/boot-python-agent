import os
import subprocess

from google.genai import types

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Runs arbitrary python file",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path to run python from, relative to the working directory",
            ),
            'args': types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(type=types.Type.STRING),
                description="Arguments to pass to the Python file (default is None)",
            )
        },
    ),
)

def run_python_file(work_dir, file_path, args=None):
    try:
        work_dir_abs = os.path.abspath(work_dir)
        target_file = os.path.normpath(os.path.join(work_dir_abs, file_path))
        valid_target_dir = os.path.commonpath([work_dir_abs, target_file]) == work_dir_abs
        if not valid_target_dir:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

        if not os.path.exists(target_file) or not os.path.isfile(target_file):
            return f'Error: "{file_path}" does not exist or is not a regular file'

        if os.path.splitext(target_file)[1] != '.py':
            return f'Error: "{file_path}" is not a Python file'

        target_file_abs = os.path.abspath(target_file)
        command = ['python', target_file_abs]
        if args is not None:
            command.extend(args)

        result = subprocess.run(command, capture_output=True, cwd=work_dir_abs, timeout=30, text=True)

        response = ''

        if result.returncode != 0:
            response += f'Process exited with code {result.returncode}\n'

        if (result.stdout is None or result.stdout == '') and (result.stderr is None or result.stderr == ''):
            response += 'No output produced'
        if result.stdout is not None and result.stdout != '':
            response += f'STDOUT: {result.stdout}'
        if result.stderr is not None and result.stderr != '':
            response += f'STDERR: {result.stderr}'

        return response
    except Exception as e:
        return f"Error: executing Python file: {e}"
