def modify_content(content):
    """Example modification function - you can customize this"""
    return content.upper()  # Convert text to uppercase as an example

def file_read_write(input_file, output_file):
    try:
        # Read from input file
        with open(input_file, 'r') as file:
            content = file.read()
        
        # Modify the content
        modified_content = modify_content(content)
        
        # Write to output file
        with open(output_file, 'w') as file:
            file.write(modified_content)
        
        print(f"File successfully modified and saved as {output_file}")
    
    except Exception as e:
        print(f"An error occurred: {e}")

# Example usage:
if __name__ == "__main__":
    input_file = input("Enter the input file name: ")
    output_file = input("Enter the output file name: ")
    file_read_write(input_file, output_file)