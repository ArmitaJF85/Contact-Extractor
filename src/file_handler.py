"""File reading and writing helpers."""
import os
import tempfile
from pathlib import Path

def read_file(file_path):
    """Read a UTF-8 text file; return None and report expected file errors."""
    try:
        return Path(file_path).read_text(encoding="utf-8")
    except FileNotFoundError:
        print("Error: File not found.")
    except PermissionError:
        print("Error: Permission denied.")
    except UnicodeDecodeError:
        print("Error: The file is not valid UTF-8 text.")
    except (OSError, TypeError, ValueError) as error:
        print(f"Error reading file: {error}")
    return None

def write_file(file_path, content):
    """Atomically replace a UTF-8 text file; return True only on success."""
    path = Path(file_path)
    temporary_path = None
    try:
        if not isinstance(content, str):
            raise TypeError("content must be a string")
        path.parent.mkdir(parents=True, exist_ok=True)
        with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", newline="", dir=str(path.parent), prefix=f".{path.name}.", suffix=".tmp", delete=False) as temporary_file:
            temporary_path = temporary_file.name
            temporary_file.write(content)
            temporary_file.flush()
            os.fsync(temporary_file.fileno())
        os.replace(temporary_path, path)
        return True
    except (OSError, TypeError, ValueError) as error:
        print(f"Error writing file: {error}")
        if temporary_path and os.path.exists(temporary_path):
            try:
                os.remove(temporary_path)
            except OSError:
                pass
        return False
