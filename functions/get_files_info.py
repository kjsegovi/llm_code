import os

from google.genai import types


def get_files_info(working_directory, directory="."):

    try:
        abs_path = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(abs_path, directory))
        valid_target_dir = os.path.commonpath([abs_path, target_dir]) == abs_path

        if not valid_target_dir:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

        dir_is_dir = os.path.isdir(target_dir)
        if not dir_is_dir:
            return f'Error: "{directory}" is not a directory'

        items = os.listdir(target_dir)
        item_string = ""
        for item in items:
            item_path = os.path.normpath(os.path.join(target_dir, item))
            item_size = os.path.getsize(item_path)
            item_is_dir = os.path.isdir(item_path)

            item_string += (
                f"- {item}: file_size={item_size} bytes, is_dir={item_is_dir}\n "
            )

        return item_string

    except Exception as e:
        return f"Error: Some error occurred when using the get_files_info function. With error: {e}"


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
