import os
from typing import Any
from google import genai
from google.genai import types


# Changed hints from 'object' to 'str' (better practice)
def get_file_content(working_directory: str, file_path: str) -> str | Any:
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(working_dir_abs, file_path))

        # Security Check
        valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs
        if not valid_target_dir:
            return f'Error: Cannot list "{file_path}" as it is outside the permitted working directory'

        # Existence Check
        if not os.path.isfile(target_dir):
            return f'Error: File not found or is not a regular file: "{file_path}"'


        MAX_CHARS = 10000
        content = ""

        # Open the file object 'f'
        with open(target_dir, "r", encoding="utf-8") as f:
            raw_content = f.read(MAX_CHARS + 1)

            if len(raw_content) > MAX_CHARS:
                content = raw_content[:MAX_CHARS]
                content += f'\n[...File "{file_path}" truncated at {MAX_CHARS} characters]'
            else:
                content = raw_content


    except Exception as e:
        return f'Error: {e}'

    return content

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Reads and returns the content of a specified file within the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to the file to read, relative to the working directory.",
            ),
        },
        required=["file_path"],
    ),
)