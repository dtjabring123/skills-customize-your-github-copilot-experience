# Starter Code: Reading and Writing Files in Python


# ── Task 1: Read and Display a File ──────────────────────────────────────────

def read_entire_file(filepath):
    """Read and return the full contents of a text file."""
    # TODO: Open the file with a `with` statement and return its contents.
    pass


def read_file_lines(filepath):
    """Read a file and print each line individually."""
    # TODO: Open the file and iterate over its lines, printing each one.
    pass


# ── Task 2: Write and Append to a File ───────────────────────────────────────

def write_file(filepath, lines):
    """Write a list of strings to a file, one per line."""
    # TODO: Open the file in write mode and write each line.
    pass


def append_to_file(filepath, line):
    """Append a single line to an existing file."""
    # TODO: Open the file in append mode and add the new line.
    pass


# ── Task 3: Handle File Errors Gracefully ────────────────────────────────────

def safe_read_file(filepath):
    """
    Try to read a file and return its contents.
    Print a helpful message and return None if the file cannot be read.
    """
    # TODO: Wrap the file read in try/except blocks.
    # Catch FileNotFoundError and at least one other exception.
    pass


# ── Example usage ─────────────────────────────────────────────────────────────
if __name__ == "__main__":
    sample_file = "sample.txt"

    # Task 2: write then append
    write_file(sample_file, ["Hello, world!", "Python is fun.", "File I/O is easy."])
    append_to_file(sample_file, "Error handling keeps programs safe.")

    # Task 1: read back what was written
    print("--- Full file ---")
    print(read_entire_file(sample_file))

    print("--- Line by line ---")
    read_file_lines(sample_file)

    # Task 3: try a file that doesn't exist
    print("--- Missing file ---")
    safe_read_file("missing.txt")
