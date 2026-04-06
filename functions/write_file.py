import os

from google.genai import types

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes contents to a file",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to file to write to, relative to the working directory (default is the working directory itself)",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="Content to be written to the file",
            ),
        },
    ),
)

def write_file(working_directory, file_path, content):
    wd_abs_path = os.path.abspath(working_directory)
    file_abs_path = os.path.normpath(os.path.join(wd_abs_path, file_path))
    print(file_abs_path)

    valid_target_dir = os.path.commonpath([wd_abs_path, file_abs_path]) == wd_abs_path

    if not valid_target_dir:
        print(f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory')
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'

    if os.path.isdir(file_path) and not os.path.isfile(file_path) :
        print(f'Error: Cannot write to "{file_path}" as it is a directory')
        return f'Error: Cannot write to "{file_path}" as it is a directory'

    try:
        os.makedirs(os.path.dirname(file_abs_path), exist_ok=True)
    except Exception as e:
        print(f"Error: {e}")
        return f"Error: {e}"

    try:
        with open(file_abs_path, "w") as f:
            f.write(content)
            print(f'Successfully wrote to "{file_path}" ({len(content)} characters written)')
            return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'

    except Exception as e:
        print(f"Error: {e}")
        return f"Error: {e}"