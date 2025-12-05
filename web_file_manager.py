#!/usr/bin/env python3
"""
Web-based File Management Automation System

A Flask web application for managing files with features:
- Rename files with sequential numbering
- Archive old files
- Delete old files
- Filter by file name patterns
- Custom age thresholds
"""

from flask import Flask, render_template, request, jsonify, send_from_directory
import os
import shutil
from datetime import datetime, timedelta
from pathlib import Path
import json

app = Flask(__name__)

# Configuration
app.config['SECRET_KEY'] = 'your-secret-key-here'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max


def get_file_age_days(file_path):
    """Calculate the age of a file in days based on modification time."""
    mod_time = os.path.getmtime(file_path)
    mod_date = datetime.fromtimestamp(mod_time)
    age = datetime.now() - mod_date
    return age.days


def get_file_info(file_path):
    """Get detailed information about a file."""
    stat = os.stat(file_path)
    return {
        'name': os.path.basename(file_path),
        'path': str(file_path),
        'size': stat.st_size,
        'size_mb': round(stat.st_size / (1024 * 1024), 2),
        'modified': datetime.fromtimestamp(stat.st_mtime).strftime('%Y-%m-%d %H:%M:%S'),
        'age_days': get_file_age_days(file_path)
    }


def filter_files(directory, name_pattern='', min_age_days=0, deep_scan=False):
    """Filter files based on criteria."""
    directory = Path(directory)
    
    if not directory.exists() or not directory.is_dir():
        return []
    
    filtered_files = []
    
    if deep_scan:
        # Recursive scan - search all subdirectories
        try:
            for file_path in directory.rglob('*'):
                if file_path.is_file():
                    # Check name pattern
                    if name_pattern and name_pattern.lower() not in file_path.name.lower():
                        continue
                    
                    # Check age
                    try:
                        age = get_file_age_days(file_path)
                        if age < min_age_days:
                            continue
                        
                        filtered_files.append(get_file_info(file_path))
                    except (PermissionError, OSError):
                        # Skip files we can't access
                        continue
        except (PermissionError, OSError):
            # If we can't access the directory, return empty list
            return []
    else:
        # Non-recursive scan - only current directory
        try:
            for file_path in directory.iterdir():
                if file_path.is_file():
                    # Check name pattern
                    if name_pattern and name_pattern.lower() not in file_path.name.lower():
                        continue
                    
                    # Check age
                    try:
                        age = get_file_age_days(file_path)
                        if age < min_age_days:
                            continue
                        
                        filtered_files.append(get_file_info(file_path))
                    except (PermissionError, OSError):
                        # Skip files we can't access
                        continue
        except (PermissionError, OSError):
            # If we can't access the directory, return empty list
            return []
    
    return sorted(filtered_files, key=lambda x: x['path'])


@app.route('/')
def index():
    """Render the main page."""
    return render_template('index.html')


@app.route('/api/browse-directory', methods=['POST'])
def browse_directory():
    """Browse directories for selection."""
    try:
        data = request.json
        current_path = data.get('path', os.path.expanduser('~'))
        
        current_path = Path(current_path)
        
        if not current_path.exists():
            return jsonify({'error': 'Path does not exist'}), 400
        
        if not current_path.is_dir():
            return jsonify({'error': 'Path is not a directory'}), 400
        
        directories = []
        
        try:
            for item in current_path.iterdir():
                if item.is_dir():
                    try:
                        # Check if we can access the directory
                        list(item.iterdir())
                        accessible = True
                    except (PermissionError, OSError):
                        accessible = False
                    
                    directories.append({
                        'name': item.name,
                        'path': str(item),
                        'accessible': accessible
                    })
        except PermissionError:
            return jsonify({'error': 'Permission denied'}), 403
        
        # Get available drives on Windows
        drives = []
        if os.name == 'nt':  # Windows
            import string
            for letter in string.ascii_uppercase:
                drive = f"{letter}:\\"
                if os.path.exists(drive):
                    drives.append({
                        'name': f"{letter}:",
                        'path': drive
                    })
        
        return jsonify({
            'current_path': str(current_path),
            'parent_path': str(current_path.parent) if current_path.parent != current_path else None,
            'directories': sorted(directories, key=lambda x: x['name'].lower()),
            'drives': drives
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/list-directories', methods=['POST'])
def list_directories():
    """List available directories."""
    try:
        data = request.json
        base_path = data.get('path', os.path.expanduser('~'))
        
        base_path = Path(base_path)
        
        if not base_path.exists():
            return jsonify({'error': 'Path does not exist'}), 400
        
        directories = []
        files = []
        
        try:
            for item in base_path.iterdir():
                if item.is_dir():
                    directories.append({
                        'name': item.name,
                        'path': str(item)
                    })
                elif item.is_file():
                    files.append({
                        'name': item.name,
                        'path': str(item)
                    })
        except PermissionError:
            return jsonify({'error': 'Permission denied'}), 403
        
        return jsonify({
            'current_path': str(base_path),
            'parent_path': str(base_path.parent) if base_path.parent != base_path else None,
            'directories': sorted(directories, key=lambda x: x['name']),
            'files': sorted(files, key=lambda x: x['name'])
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/preview-files', methods=['POST'])
def preview_files():
    """Preview files that will be affected by the operation."""
    try:
        data = request.json
        directory = data.get('directory')
        operation = data.get('operation')
        name_pattern = data.get('name_pattern', '')
        deep_scan = data.get('deep_scan', False)
        
        # Handle age_days with proper default
        age_days_raw = data.get('age_days')
        if age_days_raw is None or age_days_raw == '':
            age_days = 0
        else:
            age_days = int(age_days_raw)
        
        if not directory:
            return jsonify({'error': 'Directory is required'}), 400
        
        directory = Path(directory)
        
        if not directory.exists():
            return jsonify({'error': 'Directory does not exist'}), 400
        
        if not directory.is_dir():
            return jsonify({'error': 'Path is not a directory'}), 400
        
        # Get filtered files
        files = filter_files(directory, name_pattern, age_days, deep_scan)
        
        return jsonify({
            'files': files,
            'count': len(files),
            'operation': operation,
            'deep_scan': deep_scan
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/rename-files', methods=['POST'])
def rename_files():
    """Rename files with sequential numbering or custom name."""
    try:
        data = request.json
        directory = data.get('directory')
        name_pattern = data.get('name_pattern', '')
        deep_scan = data.get('deep_scan', False)
        custom_name = data.get('custom_name', '').strip()
        
        # Handle age_days with proper default
        age_days_raw = data.get('age_days')
        if age_days_raw is None or age_days_raw == '':
            age_days = 0
        else:
            age_days = int(age_days_raw)
        
        # Handle start_number with proper default
        start_number_raw = data.get('start_number')
        if start_number_raw is None or start_number_raw == '':
            start_number = 1
        else:
            start_number = int(start_number_raw)
        
        directory = Path(directory)
        
        if not directory.exists() or not directory.is_dir():
            return jsonify({'error': 'Invalid directory'}), 400
        
        # Get files to rename
        files_info = filter_files(directory, name_pattern, age_days, deep_scan)
        
        if not files_info:
            return jsonify({'error': 'No files match the criteria'}), 400
        
        renamed_files = []
        errors = []
        
        for idx, file_info in enumerate(files_info, start=start_number):
            file_path = Path(file_info['path'])
            suffix = file_path.suffix
            
            # Determine new name based on custom_name or default pattern
            if custom_name:
                # Use custom name with sequential number
                new_name = f"{custom_name}_{idx:03d}{suffix}"
            else:
                # Use original name with sequential number
                stem = file_path.stem
                new_name = f"{stem}_{idx:03d}{suffix}"
            
            new_path = file_path.parent / new_name
            
            # Handle name conflicts
            counter = 1
            while new_path.exists() and new_path != file_path:
                if custom_name:
                    new_name = f"{custom_name}_{idx:03d}_{counter}{suffix}"
                else:
                    stem = file_path.stem
                    new_name = f"{stem}_{idx:03d}_{counter}{suffix}"
                new_path = file_path.parent / new_name
                counter += 1
            
            try:
                file_path.rename(new_path)
                renamed_files.append({
                    'old_name': file_info['name'],
                    'new_name': new_name
                })
            except Exception as e:
                errors.append({
                    'file': file_info['name'],
                    'error': str(e)
                })
        
        return jsonify({
            'success': True,
            'renamed': renamed_files,
            'count': len(renamed_files),
            'errors': errors
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/archive-files', methods=['POST'])
def archive_files():
    """Archive files to a subdirectory."""
    try:
        data = request.json
        directory = data.get('directory')
        name_pattern = data.get('name_pattern', '')
        deep_scan = data.get('deep_scan', False)
        
        # Handle age_days with proper default
        age_days_raw = data.get('age_days')
        if age_days_raw is None or age_days_raw == '':
            age_days = 180
        else:
            age_days = int(age_days_raw)
        
        directory = Path(directory)
        
        if not directory.exists() or not directory.is_dir():
            return jsonify({'error': 'Invalid directory'}), 400
        
        # Get files to archive
        files_info = filter_files(directory, name_pattern, age_days, deep_scan)
        
        if not files_info:
            return jsonify({'error': 'No files match the criteria'}), 400
        
        # Create archive directory
        archive_dir_name = f"archive_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
        archive_dir = directory / archive_dir_name
        
        try:
            archive_dir.mkdir(exist_ok=True)
        except Exception as e:
            return jsonify({'error': f'Failed to create archive directory: {e}'}), 500
        
        archived_files = []
        errors = []
        
        for file_info in files_info:
            file_path = Path(file_info['path'])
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
                archived_files.append({
                    'name': file_info['name'],
                    'destination': str(dest_path)
                })
            except Exception as e:
                errors.append({
                    'file': file_info['name'],
                    'error': str(e)
                })
        
        return jsonify({
            'success': True,
            'archived': archived_files,
            'count': len(archived_files),
            'archive_directory': archive_dir_name,
            'errors': errors
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/delete-files', methods=['POST'])
def delete_files():
    """Delete files permanently."""
    try:
        data = request.json
        directory = data.get('directory')
        name_pattern = data.get('name_pattern', '')
        deep_scan = data.get('deep_scan', False)
        
        # Handle age_days with proper default
        age_days_raw = data.get('age_days')
        if age_days_raw is None or age_days_raw == '':
            age_days = 365
        else:
            age_days = int(age_days_raw)
        
        directory = Path(directory)
        
        if not directory.exists() or not directory.is_dir():
            return jsonify({'error': 'Invalid directory'}), 400
        
        # Get files to delete
        files_info = filter_files(directory, name_pattern, age_days, deep_scan)
        
        if not files_info:
            return jsonify({'error': 'No files match the criteria'}), 400
        
        deleted_files = []
        errors = []
        
        for file_info in files_info:
            file_path = Path(file_info['path'])
            
            try:
                file_path.unlink()
                deleted_files.append({
                    'name': file_info['name'],
                    'size_mb': file_info['size_mb']
                })
            except Exception as e:
                errors.append({
                    'file': file_info['name'],
                    'error': str(e)
                })
        
        total_size = sum(f['size_mb'] for f in deleted_files)
        
        return jsonify({
            'success': True,
            'deleted': deleted_files,
            'count': len(deleted_files),
            'total_size_mb': round(total_size, 2),
            'errors': errors
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500


if __name__ == '__main__':
    print("\n" + "="*60)
    print("File Management Web Server Starting...")
    print("="*60)
    print("\nAccess the application at: http://localhost:5000")
    print("\nPress CTRL+C to stop the server\n")
    print("="*60 + "\n")
    
    app.run(debug=True, host='0.0.0.0', port=5000)
