def file_read_write():
    try:
        # Ask user for input file
        input_file = input("Enter the name of the file to read: ")

        # Try opening the file
        with open(input_file, "r") as infile:
            content = infile.read()

        # Modify the content (example: make it uppercase)
        modified_content = content.upper()

        # Write to a new file
        output_file = "modified_" + input_file
        with open(output_file, "w") as outfile:
            outfile.write(modified_content)

        print(f"✅ File modified successfully! Saved as: {output_file}")

    except FileNotFoundError:
        print("❌ Error: The file was not found. Please check the filename.")
    except PermissionError:
        print("❌ Error: Permission denied. You cannot read this file.")
    except Exception as e:
        print(f"⚠️ An unexpected error occurred: {e}")



