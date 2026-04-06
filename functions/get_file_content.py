import os
from google.genai import types

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Gets the first 10,000 characters of a file",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to file to read, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)

MAX_CHARS = 10000

def get_file_content(working_directory, file_path):
    wd_abs_path = os.path.abspath(working_directory)
    file_abs_path = os.path.normpath(os.path.join(wd_abs_path, file_path))

    valid_target_dir = os.path.commonpath([wd_abs_path, file_abs_path]) == wd_abs_path

    if not valid_target_dir:
        print(f'Error: Cannot read "{file_path}" as it is outside the permitted working directory')
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'

    if os.path.isdir(file_abs_path):
        print(f'Error: File not found or is not a regular file: "{file_path}"')
        return f'Error: File not found or is not a regular file: "{file_path}"'

    try:
        with open(file_abs_path, "r") as f:
            content = f.read(MAX_CHARS)

            if f.read(1):
                content += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'

    except Exception as e:
        print(f"Error: {e}")
        return f"Error: {e}"

    print(content)
    return content

