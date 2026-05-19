# 📘 Assignment: Reading and Writing Files in Python

## 🎯 Objective

Learn how to read from and write to text files in Python using the `open()` function and `with` statements.
You will also practice handling common file-related exceptions so your programs fail gracefully instead of crashing.

## 📝 Tasks

### 🛠️ Read and Display a File

#### Description
Open an existing text file and print its contents to the console.
Practice reading the whole file at once and reading it line by line.

#### Requirements
Completed program should:

- Open a text file using a `with` statement
- Read and print the entire file contents using `.read()`
- Read and print each line individually using `.readlines()` or a `for` loop
- Example output for a file containing two lines:
  ```
  Hello, world!
  Python is fun.
  ```

### 🛠️ Write and Append to a File

#### Description
Create a new text file by writing data to it, then add more content without overwriting the original.

#### Requirements
Completed program should:

- Write at least three lines to a new file using write mode (`"w"`)
- Reopen the same file in append mode (`"a"`) and add one more line
- Verify the final file contains all four lines when read back

### 🛠️ Handle File Errors Gracefully

#### Description
Add error handling so your program responds clearly when something goes wrong, such as a missing file or a permission issue.

#### Requirements
Completed program should:

- Wrap file operations in a `try/except` block
- Catch `FileNotFoundError` and print a helpful message instead of crashing
- Catch a second exception type (e.g. `PermissionError` or a general `Exception`) as a fallback
- Example output when the file does not exist:
  ```
  Error: The file "data.txt" was not found. Please check the filename and try again.
  ```
