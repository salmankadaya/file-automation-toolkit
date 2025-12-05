# File Management Automation Script

A complete Python script that automates boring file management tasks within a specified directory.

## Features

1. **Rename Files** - Add sequential numbering to all files
2. **Archive Old Files** - Move files older than 6 months to an archive folder
3. **Delete Very Old Files** - Permanently delete files older than 1 year

## Requirements

- Python 3.6 or higher
- No external dependencies (uses only standard library)

## Installation

No installation required. Simply download `file_manager.py` and run it with Python.

## Usage

### 1. Rename Files

Renames all files in the target directory by appending a sequential, zero-padded count.

**Example:**
- `document.txt` → `document_001.txt`
- `photo.jpg` → `photo_002.jpg`
- `report.pdf` → `report_003.pdf`

**Command:**
```bash
python file_manager.py --rename /path/to/directory
```

**Windows Example:**
```bash
python file_manager.py --rename "C:\Users\YourName\Documents\MyFiles"
```

**Linux/Mac Example:**
```bash
python file_manager.py --rename ~/Documents/MyFiles
```

---

### 2. Archive Old Files

Identifies and moves all files older than 6 months (based on modification time) into a new subdirectory named `archive_YYYYMMDD`.

**Command:**
```bash
python file_manager.py --archive /path/to/directory
```

**Example:**
```bash
python file_manager.py --archive "C:\Users\YourName\Downloads"
```

**What happens:**
- Files older than 6 months are identified
- A list of files to be archived is displayed
- An archive folder is created (e.g., `archive_20241204`)
- Files are moved into the archive folder

---

### 3. Delete Very Old Files

Identifies and permanently deletes all files older than 1 year (based on modification time).

**⚠️ WARNING:** This action is permanent and cannot be undone!

**Command:**
```bash
python file_manager.py --delete /path/to/directory
```

**Example:**
```bash
python file_manager.py --delete "C:\Users\YourName\OldProjects"
```

**What happens:**
- Files older than 1 year are identified
- A list of files to be deleted is displayed
- Files are permanently deleted

---

## Command-Line Help

To see all available options:

```bash
python file_manager.py --help
```

## Safety Features

- **Preview Lists**: For `--archive` and `--delete` operations, the script displays a complete list of files that will be affected before taking action
- **Age Display**: Shows the age of each file in days
- **Error Handling**: Gracefully handles errors and reports issues
- **Name Conflict Resolution**: Automatically handles duplicate filenames

## Examples

### Rename all files in current directory
```bash
python file_manager.py --rename .
```

### Archive old downloads
```bash
python file_manager.py --archive ~/Downloads
```

### Clean up old temporary files
```bash
python file_manager.py --delete /tmp/old_files
```

## Notes

- The script only processes files, not subdirectories
- File age is determined by modification time
- 6 months = 180 days
- 1 year = 365 days
- Archive folders are created with the current date (YYYYMMDD format)
- The script is safe to run multiple times

## Troubleshooting

**"Directory does not exist" error:**
- Check that the path is correct
- Use quotes around paths with spaces
- Use absolute paths for clarity

**Permission errors:**
- Ensure you have read/write permissions for the directory
- On Windows, run Command Prompt as Administrator if needed
- On Linux/Mac, use `sudo` if necessary (not recommended for user files)

**Files not being processed:**
- Verify files meet the age criteria
- Check that they are files, not directories
- Ensure they're not hidden system files

## License

This script is provided as-is for automation purposes. Use at your own risk.
