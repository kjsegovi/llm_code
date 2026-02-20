import os
from google.genai import types
from config import MAX_CHARACTER_COUNT

def get_file_content(working_directory, file_path):
    abs_path = os.path.abspath(working_directory)
    target_path = os.path.normpath(os.path.join(abs_path, file_path))
    valid_target_dir = os.path.commonpath([abs_path, target_path]) == abs_path

    try: 
        valid_file = os.path.isfile(target_path)

        if not valid_target_dir:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        
        if not valid_file:
            return f'Error: File not found or is not a regular file: "{file_path}"'
        
        with open(target_path, 'r') as file:
            file_contents = file.read(MAX_CHARACTER_COUNT)
            if file.read(1):
                file_contents += f'[...File "{file_path}" truncated at {MAX_CHARACTER_COUNT} characters]'

        return file_contents
    except:
        return f"Error: There was an error reading the contents of {target_path}"


schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Gives the content of the file up to 10k characters. If there are more than 10k characters the file is truncated with [...File ",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
          "target_path": types.Schema(
              type=types.Type.STRING,
              description="target path to read content from the file. This is just the name of the file",
          ),
        },
        required=["target_path"],
    ),
)