import os
from google import genai
from google.genai import types

def get_files_info(working_directory,directory="."):
    try:
        working_dir_abs=os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(working_dir_abs, directory))
    # Will be True or False
        valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs
        if valid_target_dir==False:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        if not os.path.isdir(target_dir):
            return f'Error: "{directory}" is not a directory'
        file_list=os.listdir(target_dir)
        results=[]
        for file in file_list:
            file_path=os.path.join(target_dir,file)
            size=os.path.getsize(file_path)
            check_is_dir=os.path.isdir(file_path)
            line=f'- {file}: file_size={size} bytes, is_dir={check_is_dir}'
            results.append(line)
        return "\n".join(results)
    except Exception as e:
        return f'Error: {e}'
get_files_info("../calculator")
schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)