import os
from google.genai import types

def write_file(working_directory, file_path, content):
    abs_path = os.path.abspath(working_directory)
    target_path = os.path.normpath(os.path.join(abs_path, file_path))

    try: 
        valid_target_dir = os.path.commonpath([abs_path, target_path]) == abs_path
        valid_file = os.path.isdir(target_path)

        if not valid_target_dir:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        
        if valid_file:
            return f'Error: Cannot write to "{file_path}" as it is a directory'
        
        # need to make parent directories 
        os.makedirs(abs_path, exist_ok=True)

        with open(target_path, "w") as file:
            file.write(content)
        
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
        
    except Exception as e: 
        return f"Error: There was an error writing content to {file_path} with error {e}"

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Write contents to a file. The content is in the variable content and the file to write to is in file_path. The output will be either an error or a success message.",
    parameters=types.Schema(
      type=types.Type.OBJECT,
        properties={
          "file_path": types.Schema(
              type=types.Type.STRING,
              description="File path of the document that is going to be written to. Only needs to be the file name",
          ),
          "content": types.Schema(
            type=types.Type.STRING,
              description="The content that will be written to the file. Must have some string."
          ),
        },
        required=["file_path", "content"],
    ),
)