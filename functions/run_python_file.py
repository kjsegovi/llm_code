import os
import subprocess
from google.genai import types

def run_python_file(working_directory, file_path, args=None):
    abs_path = os.path.abspath(working_directory)
    target_path = os.path.normpath(os.path.join(abs_path, file_path))

    try: 
        valid_target_dir = os.path.commonpath([abs_path, target_path]) == abs_path
        valid_file = os.path.isfile(target_path)

        if not valid_target_dir:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if not valid_file:
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if file_path[-3:] != ".py":
            return f'Error: "{file_path}" is not a Python file'
        
        command = ["python", target_path]
        if args:
            command.extend(args)
        
        print(command)

        subprocess_output = subprocess.run(command, capture_output=True,text=True, timeout=30)

        output_string = ""
        if subprocess_output.returncode  != 0:
            output_string += f"Process exited with code {subprocess_output.returncode }\n"
        if not subprocess_output.stdout and not subprocess_output.stderr:
            output_string += "No output produced\n"
        else:
            if subprocess_output.stdout:
                output_string += f"STDOUT: {subprocess_output.stdout}"
            if subprocess_output.stderr:
                output_string += f"STDERR: {subprocess_output.stderr}"
        
        return output_string

    except Exception as e: 
        return f"Error: executing Python file: {e}"

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Executes a Python file and returns its output. Use this when the user asks to run or execute a Python file. The file_path must include the .py extension.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path of the python file that needs to be run. Must contain .py extension",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                description="An array of args. The default is None. Needs to be a list",
                items=types.Schema(type=types.Type.STRING),
            ),
        },
        required=["file_path"]
    ),
)