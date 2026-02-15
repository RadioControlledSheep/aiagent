import os

from google.genai import types


def get_files_info(working_directory, directory="."):
    try:
        working_dir_abs = os.path.abspath(working_directory)
        full_target_path = os.path.normpath(os.path.join(working_dir_abs, directory))
        # Will be True or False
        if os.path.commonpath([working_dir_abs, full_target_path]) != working_dir_abs:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        if not os.path.isdir(directory):
            return f'Error: "{directory}" is not a directory'
        files = os.listdir(full_target_path)
        file_info = []  # name, size in bytes, is dir
        for file in files:
            filepath = os.path.join(full_target_path, file)
            size = os.path.getsize(filepath)
            is_dir = os.path.isdir(filepath)
            file_details = f"{file}: file_size={size} btyes, is_dir={is_dir}"
            file_info.append(file_details)

        return "\n".join(file_info)
    except FileNotFoundError as e:
        print(f"FileNotFoundError: {e}")
    except Exception as e:
        return f"Error listing files: {e}"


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
