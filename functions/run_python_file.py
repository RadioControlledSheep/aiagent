import os
import subprocess


def run_python_file(working_directory, file_path, args=None):
    try:
        abs_working_dir = os.path.abspath(working_directory)
        abs_file_path = os.path.normpath(os.path.join(abs_working_dir, file_path))
        # Will be True or False
        if os.path.commonpath([abs_working_dir, abs_file_path]) != abs_working_dir:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(abs_file_path):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if not file_path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'

        command = ["python", abs_file_path]
        if args:
            for arg in args:
                command.extend(arg)

        result = subprocess.run(
            command, cwd=abs_working_dir, capture_output=True, text=True, timeout=30
        )

        output_text = "\n"
        if result.returncode != 0:
            output_text += f"Process exited with code {return_code}\n"
        if not result.stdout and not result.stderr:
            output_text += "No output produced"
        if result.stdout:
            output_text += f"STDOUT:\n {result.stdout}\n"
        if result.stderr:
            output_text += f"STDERR:\n{result.stderr}\n"

        return output_text
    except Exception as e:
        return f"Error: executing python file: {e}"
