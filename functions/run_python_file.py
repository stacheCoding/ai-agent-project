import os
import subprocess

schema_run_pyhon_file = {
    "type": "function",
    "function": {
        "name":"run_pyhon_file",
        "description": "Runs a function at the designated file path and passes in the designated args/parameters",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "The path of the desired function to be run"
                },
                "args": {
                    "type": "array",
                    "items": "string",
                    "description": "Arguments to be passed into the designated function"
                },
            },
            "required": ["file_path", "args"],
        },
    },
}

def run_python_file(
    working_directory: str, file_path: str, args: list[str] | None = None
) -> str:
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_path = os.path.normpath(os.path.join(working_dir_abs, file_path))

        valid_target_path = (
            os.path.commonpath([working_dir_abs, target_path]) == working_dir_abs
        )
        if not valid_target_path:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(target_path):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if not file_path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'
        command = ["python", target_path]
        if args:
            command.extend(args)
        exit_string = ""
        complete = subprocess.run(command,cwd=working_dir_abs, capture_output=True, text=True, timeout=30)
        if complete.returncode:
            exit_string += f"Process exited with code {complete.returncode}\n"
        if not complete.stdout  and not complete.stderr:
            exit_string += "No output produced"
        if complete.stdout:
            exit_string += f"STDOUT: {complete.stdout}\n"
        if complete.stderr:
            exit_string += f"STDERR: {complete.stderr}\n"
        return exit_string

    except Exception as e:
        return f"Error: executing Python file: {e}"
