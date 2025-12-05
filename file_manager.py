#!/usr/bin/env python3
"""
File Management Automation Script

This script automates boring file management tasks including:
- Renaming files with sequential numbering
- Archiving old files (older than 6 months)
- Deleting very old files (older than 1 year)

Usage Examples:
    # Rename all files in a directory
    python file_manager.py --rename /path/to/directory
    
    # Archive files older than 6 months
    python file_manager.py --archive /path/to/directory
    
    # Delete files older than 1 year
    python file_manager.py --delete /path/to/directory
"""

import argparse
import os
import shutil
from datetime import datetime, timedelta
from pathlib import Path


def get_file_age_days(file_path):
    """Calculate the age of a file in days based on modification time."""
    mod_time = os.path.getmtime(file_path)
    mod_date = datetime.fromtimestamp(mod_time)
    age = datetime.now() - mod_date
    return age.days


def rename_files(directory):
    """Rename all files in directory with sequential numbering."""
    directory = Path(directory)
    
    if not directory.exists():
        print(f"Error: Directory '{directory}' does not exist.")
        return
    
    if not directory.is_dir():
        print(f"Error: '{directory}' is not a directory.")
        return
    
    # Get all files (not directories)
    files = [f for f in directory.iterdir() if f.is_file()]
    
    if not files:
        print(f"No files found in '{directory}'.")
        return
    
    print(f"\nRenaming {len(files)} files in '{directory}'...\n")
    
    # Sort files for consistent ordering
    files.sort()
    
    renamed_count = 0
    for idx, file_path in enumerate(files, start=1):
        # Create new name with zero-padded count
        stem = file_path.stem
        suffix = file_path.suffix
        new_name = f"{stem}_{idx:03d}{suffix}"
        new_path = file_path.parent / new_name
        
        # Handle name conflicts
        counter = 1
        while new_path.exists() and new_path != file_path:
            new_name = f"{stem}_{idx:03d}_{counter}{suffix}"
            new_path = file_path.parent / new_name
            counter += 1
        
        try:
            file_path.rename(new_path)
            print(f"Renamed: {file_path.name} -> {new_name}")
            renamed_count += 1
        except Exception as e:
            print(f"Error renaming {file_path.name}: {e}")
    
    print(f"\nSuccessfully renamed {renamed_count} files.")


def archive_old_files(directory):
    """Archive files older than 6 months to a dated subdirectory."""
    directory = Path(directory)
    
    if not directory.exists():
        print(f"Error: Directory '{directory}' does not exist.")
        return
    
    if not directory.is_dir():
        print(f"Error: '{directory}' is not a directory.")
        return
    
    # Calculate cutoff date (6 months ago)
    cutoff_date = datetime.now() - timedelta(days=180)
    
    # Find files older than 6 months
    old_files = []
    for file_path in directory.iterdir():
        if file_path.is_file():
            mod_time = datetime.fromtimestamp(os.path.getmtime(file_path))
            if mod_time < cutoff_date:
                old_files.append(file_path)
    
    if not old_files:
        print(f"No files older than 6 months found in '{directory}'.")
        return
    
    # Display files to be archived
    print(f"\nFiles to be archived (older than 6 months):\n")
    for file_path in old_files:
        age_days = get_file_age_days(file_path)
        print(f"  - {file_path.name} (age: {age_days} days)")
    
    print(f"\nTotal: {len(old_files)} files will be archived.")
    
    # Create archive directory
    archive_dir_name = f"archive_{datetime.now().strftime('%Y%m%d')}"
    archive_dir = directory / archive_dir_name
    
    try:
        archive_dir.mkdir(exist_ok=True)
        print(f"\nArchive directory created: {archive_dir_name}")
    except Exception as e:
        print(f"Error creating archive directory: {e}")
        return
    
    # Move files to archive
    archived_count = 0
    print("\nArchiving files...\n")
    for file_path in old_files:
        dest_path = archive_dir / file_path.name
        
        # Handle name conflicts
        counter = 1
        while dest_path.exists():
            stem = file_path.stem
            suffix = file_path.suffix
            dest_path = archive_dir / f"{stem}_{counter}{suffix}"
            counter += 1
        
        try:
            shutil.move(str(file_path), str(dest_path))
            print(f"Archived: {file_path.name}")
            archived_count += 1
        except Exception as e:
            print(f"Error archiving {file_path.name}: {e}")
    
    print(f"\nSuccessfully archived {archived_count} files to '{archive_dir_name}'.")


def delete_old_files(directory):
    """Delete files older than 1 year."""
    directory = Path(directory)
    
    if not directory.exists():
        print(f"Error: Directory '{directory}' does not exist.")
        return
    
    if not directory.is_dir():
        print(f"Error: '{directory}' is not a directory.")
        return
    
    # Calculate cutoff date (1 year ago)
    cutoff_date = datetime.now() - timedelta(days=365)
    
    # Find files older than 1 year
    old_files = []
    for file_path in directory.iterdir():
        if file_path.is_file():
            mod_time = datetime.fromtimestamp(os.path.getmtime(file_path))
            if mod_time < cutoff_date:
                old_files.append(file_path)
    
    if not old_files:
        print(f"No files older than 1 year found in '{directory}'.")
        return
    
    # Display files to be deleted
    print(f"\nFiles to be PERMANENTLY DELETED (older than 1 year):\n")
    for file_path in old_files:
        age_days = get_file_age_days(file_path)
        print(f"  - {file_path.name} (age: {age_days} days)")
    
    print(f"\nTotal: {len(old_files)} files will be PERMANENTLY DELETED.")
    print("\nProceeding with deletion...\n")
    
    # Delete files
    deleted_count = 0
    for file_path in old_files:
        try:
            file_path.unlink()
            print(f"Deleted: {file_path.name}")
            deleted_count += 1
        except Exception as e:
            print(f"Error deleting {file_path.name}: {e}")
    
    print(f"\nSuccessfully deleted {deleted_count} files.")


def main():
    parser = argparse.ArgumentParser(
        description="Automate boring file management tasks",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python file_manager.py --rename /path/to/directory
  python file_manager.py --archive /path/to/directory
  python file_manager.py --delete /path/to/directory
        """
    )
    
    # Create mutually exclusive group for actions
    action_group = parser.add_mutually_exclusive_group(required=True)
    action_group.add_argument(
        '--rename',
        metavar='DIRECTORY',
        help='Rename all files with sequential numbering'
    )
    action_group.add_argument(
        '--archive',
        metavar='DIRECTORY',
        help='Archive files older than 6 months'
    )
    action_group.add_argument(
        '--delete',
        metavar='DIRECTORY',
        help='Delete files older than 1 year'
    )
    
    args = parser.parse_args()
    
    # Execute the appropriate action
    if args.rename:
        rename_files(args.rename)
    elif args.archive:
        archive_old_files(args.archive)
    elif args.delete:
        delete_old_files(args.delete)


if __name__ == "__main__":
    main()
