import os

def get_files_info(working_directory, directory="."):
    path = os.path.abspath(working_directory)
    joined_path = os.path.join(path, directory)
    final_path = os.path.normpath(joined_path)

    valid_target_dir = os.path.commonpath([final_path, working_directory]) == final_path
    if valid_target_dir:
        print(valid_target_dir)
    else:
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    
    is_dir = os.path.isdir(final_path)
    if not is_dir:
        return f'Error: "{directory}" is not a directory'
    
    item_in_dir = os.listdir(is_dir)
    return_item_string = ""
    for item in item_in_dir:
        item_size = os.path.getsize(item)
        item_dir = os.path.isfile(item)
        item_string = f"- {item}: file_size={item_size}, is_dir={item_dir}\n"
        return_item_string += item_string

    print


if __name__ == "__main__":
    get_files_info("calculator")