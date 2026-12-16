def read_file(file_path):
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            content = file.read()
            return content

    except FileNotFoundError:
        print("Error: File not found.")
        return None

    except PermissionError:
        print("Error: Permission denied.")
        return None

    except UnicodeDecodeError:
        print("Error: Cannot read this file.")
        return None

    except OSError:
        print("Error: Something went wrong while reading the file.")
        return None
