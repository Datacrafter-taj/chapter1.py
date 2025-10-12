import os

def print_directory_contents(path): 
    """
    Print the names of files and subdirectories in the given directory.
    """
    try:
        entries = os.listdir(path) 
    except FileNotFoundError:
        print(f"The path {path} does not exist.")
        return
    except PermissionError:
        print(f"Permission denied to access {path}.")
        return

    print(f"Contents of directory: {path}")
    for entry in entries:
        print(entry)

if __name__ == "__main__":
    directory_path = input("Enter directory path (or leave blank for current directory): ").strip()
    if not directory_path:
        directory_path = os.getcwd()  # current working directory
    print_directory_contents(directory_path)
