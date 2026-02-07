import os
import subprocess
from google import genai
from google.genai import types

def run_python_file(working_directory, file_path, args=None):
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(working_dir_abs, file_path))

        # Security Check
        valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs
        if not valid_target_dir:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

        # Existence Check
        if not os.path.isfile(target_dir):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if not file_path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'
        command = ["python", target_dir]

        if args:
            command.extend(args)

        try:
            result = subprocess.run(
                command,
                cwd=working_directory,  # Run "from" the calculator folder
                capture_output=True,  # Catch the text
                text=True,  # Decode bytes to string
                timeout=30  # Safety stop
            )
        except subprocess.TimeoutExpired:
            return "Error: Script execution timed out (30s limit)"
        output_lines = []

        if result.returncode != 0:
            output_lines.append(f"Process exited with code {result.returncode}")

            # Check for empty output
        if not result.stdout and not result.stderr:
            output_lines.append("No output produced")
        else:
            # Add Standard Output if it exists
            if result.stdout:
                output_lines.append(f"STDOUT:\n{result.stdout}")

            # Add Standard Error (Warnings/Logs) if it exists
            if result.stderr:
                output_lines.append(f"STDERR:\n{result.stderr}")

        return "\n".join(output_lines)

    except Exception as e:
        return f'Error: {e}'


schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Executes a Python file in a subprocess and returns the output (stdout/stderr).",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to the Python file to execute, relative to the working directory.",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(type=types.Type.STRING),
                description="A list of command-line arguments to pass to the Python script.",
            ),
        },
        required=["file_path"],
    ),
)