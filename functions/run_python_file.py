import os
import subprocess
import sys
from google.genai import types

def run_python_file(working_directory: str, file_path: str, args=[]):
    abs_working_dir = os.path.abspath(working_directory)
    abs_file_path = os.path.abspath(os.path.join(working_directory, file_path))
    if not abs_file_path.startswith(abs_working_dir):
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    if not os.path.isfile(abs_file_path):
        return f'Error: File "{file_path}" not found.'
    if not file_path.endswith(".py"):
        return f'Error: "{file_path}" is not a Python file.'
    
    try: 
        final_args = [sys.executable, file_path]
        final_args.extend(args)
        output = subprocess.run(final_args, cwd=abs_working_dir, timeout=30, capture_output=True, text=True)
        final_str = f"{output.stdout} {output.stderr}" 
        if output.stdout == "" and output.stderr == "":
            final_str = "No output produced.\n"
        if output.returncode != 0:
            final_str += f"Process exited with code {output.returncode}"
        return final_str    
    except Exception as e:
        return f"Error: executing python file {e}"
    
schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="runs python file",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="the file to run",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                description="optional array of strings",
                items=types.Schema(
                    type=types.Type.STRING
                )
            ),
        },
    ),
)


