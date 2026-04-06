import subprocess
import os
from google.genai import types

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Runs a python file within the current working directory",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to file to run, relative to the working directory (default is the working directory itself)",
            ),
            "args": types.Schema(
                type=types.Type.STRING,
                description="Arguments for the python file being called",
            ),
        },
    ),
)

def run_python_file(working_directory, file_path, args=None):
    wd_abs_path = os.path.abspath(working_directory)
    file_abs_path = os.path.normpath(os.path.join(wd_abs_path, file_path))

    valid_target_dir = os.path.commonpath([wd_abs_path, file_abs_path]) == wd_abs_path

    if not valid_target_dir:
        print(f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory')
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

    if not os.path.isfile(file_abs_path):
        print(f'Error: "{file_path}" does not exist or is not a regular file')
        return f'Error: "{file_path}" does not exist or is not a regular file'

    if ".py" != file_abs_path[-3:]:
        print(f'Error: "{file_path}" is not a Python file')
        return f'Error: "{file_path}" is not a Python file'
    
    command = ["python", file_abs_path]

    if args:
        command.extend(args)
    try:
        complete_proc = subprocess.run(command, capture_output=True, text=True, timeout=30)
        formated_responce = f""

        if complete_proc.returncode != 0:
            formated_responce += f"Process exited with code {complete_proc.returncode} "

        if complete_proc.stdout == "" and complete_proc.stderr == "":
            formated_responce += f"No output produced"
        else:
            formated_responce += f"STDOUT: {complete_proc.stdout}STDERR: {complete_proc.stderr}"

        print(formated_responce)
        return formated_responce
    except Exception as e:
        return f"Error: executing Python file: {e}"


    

        



    

    