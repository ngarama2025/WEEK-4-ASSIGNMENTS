def read_file_safely(filename):
    try:
        with open(filename, 'r') as file:
            content = file.read()
        print("File content:")
        print(content)
        return content
    except FileNotFoundError:
        print(f"Error: The file '{filename}' does not exist.")
    except PermissionError:
        print(f"Error: You don't have permission to read '{filename}'.")
    except IsADirectoryError:
        print(f"Error: '{filename}' is a directory, not a file.")
    except UnicodeDecodeError:
        print(f"Error: Could not decode the contents of '{filename}'.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    filename = input("Enter the filename to read: ")
    read_file_safely(filename)
