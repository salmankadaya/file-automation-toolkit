# Design Document

## Overview

The File Management Automation System is a web-based application built with Flask (backend) and vanilla JavaScript (frontend) that automates common file management tasks. The system provides a clean, intuitive interface for renaming, archiving, and deleting files based on various criteria including name patterns, file age, and directory depth.

## Architecture

### High-Level Architecture

```
┌─────────────────┐
│   Web Browser   │
│   (Frontend)    │
└────────┬────────┘
         │ HTTP/JSON
         ▼
┌─────────────────┐
│  Flask Server   │
│   (Backend)     │
└────────┬────────┘
         │ File System API
         ▼
┌─────────────────┐
│  File System    │
│  (OS Level)     │
└─────────────────┘
```

### Technology Stack

**Backend:**
- Python 3.10+
- Flask 3.0.0 (Web framework)
- pathlib (File operations)
- datetime (Date/time handling)
- shutil (File moving)

**Frontend:**
- HTML5 (Structure)
- CSS3 (Styling with Grid, Flexbox, Animations)
- Vanilla JavaScript ES6+ (Logic)
- Fetch API (HTTP requests)

## Components and Interfaces

### Backend Components

#### 1. Flask Application (`web_file_manager.py`)

**Responsibilities:**
- HTTP request handling
- API endpoint routing
- File system operations
- Error handling

**Key Functions:**

```python
def get_file_age_days(file_path: Path) -> int
    """Calculate file age in days from modification time"""

def get_file_info(file_path: Path) -> dict
    """Extract file metadata (name, size, date, age)"""

def filter_files(directory: Path, name_pattern: str, 
                 min_age_days: int, deep_scan: bool) -> list
    """Filter files based on criteria"""
```

#### 2. API Endpoints

**`POST /api/browse-directory`**
- Input: `{path: string}`
- Output: `{current_path, parent_path, directories[], drives[]}`
- Purpose: Directory navigation for browser

**`POST /api/preview-files`**
- Input: `{directory, operation, name_pattern, age_days, deep_scan}`
- Output: `{files[], count, operation, deep_scan}`
- Purpose: Preview files matching criteria

**`POST /api/rename-files`**
- Input: `{directory, name_pattern, age_days, deep_scan, custom_name, start_number}`
- Output: `{success, renamed[], count, errors[]}`
- Purpose: Rename files with sequential numbering

**`POST /api/archive-files`**
- Input: `{directory, name_pattern, age_days, deep_scan}`
- Output: `{success, archived[], count, archive_directory, errors[]}`
- Purpose: Move old files to archive folder

**`POST /api/delete-files`**
- Input: `{directory, name_pattern, age_days, deep_scan}`
- Output: `{success, deleted[], count, total_size_mb, errors[]}`
- Purpose: Permanently delete old files

### Frontend Components

#### 1. Operation Selection

**Component:** Operation Cards
**Purpose:** Allow user to select rename, archive, or delete
**Behavior:** Shows/hides relevant configuration fields based on selection

#### 2. Configuration Form

**Fields:**
- Directory path (text input + browse button)
- File name pattern (optional text input)
- Custom file name (rename only, optional)
- Minimum file age (archive/delete only)
- Start numbering from (rename only, optional)
- Deep scan checkbox

**Validation:**
- Directory is required
- Age must be >= 0
- Start number must be >= 1

#### 3. Directory Browser Modal

**Components:**
- Current path display
- Drive buttons (Windows only)
- Directory list with icons
- Parent folder button
- Select folder button

**Features:**
- Click to navigate
- Permission indicators
- Keyboard support (ESC to close)

#### 4. File Preview

**Display:**
- File count
- File list with details (name, path, size, date, age)
- Scrollable container
- Execute and reset buttons

#### 5. Results Display

**Information:**
- Success message
- Operation details
- Processed file list
- Error list (if any)
- Statistics (count, size freed, etc.)

## Data Models

### File Information Object

```javascript
{
    name: string,        // Filename with extension
    path: string,        // Full file path
    size: number,        // Size in bytes
    size_mb: number,     // Size in megabytes (rounded)
    modified: string,    // Modification date (YYYY-MM-DD HH:MM:SS)
    age_days: number     // Age in days
}
```

### Directory Information Object

```javascript
{
    name: string,        // Directory name
    path: string,        // Full directory path
    accessible: boolean  // Whether user can access
}
```

### Operation Result Object

```javascript
{
    success: boolean,
    count: number,
    [operation_specific_data],
    errors: [
        {
            file: string,
            error: string
        }
    ]
}
```

## Correctness Properties

*A property is a characteristic or behavior that should hold true across all valid executions of a system—essentially, a formal statement about what the system should do. Properties serve as the bridge between human-readable specifications and machine-verifiable correctness guarantees.*

### Property 1: File Age Calculation Consistency
*For any* file with a modification time, calculating its age twice within the same second should return the same value.
**Validates: Requirements 6.4**

### Property 2: Filter Intersection
*For any* set of files and multiple filter criteria, the result should contain only files matching all criteria (AND logic, not OR).
**Validates: Requirements 6.5**

### Property 3: Sequential Numbering Uniqueness
*For any* set of files being renamed, no two files should receive the same final name.
**Validates: Requirements 1.3, 1.4**

### Property 4: Archive Folder Creation
*For any* archive operation, the system should create exactly one archive folder with a unique timestamp.
**Validates: Requirements 2.2**

### Property 5: File Extension Preservation
*For any* rename operation, the file extension of each file should remain unchanged.
**Validates: Requirements 1.5**

### Property 6: Deep Scan Completeness
*For any* directory with deep scan enabled, all accessible files in all subdirectories should be included in results.
**Validates: Requirements 5.1**

### Property 7: Permission Error Recovery
*For any* operation encountering permission errors, the system should continue processing remaining files.
**Validates: Requirements 5.4, 9.2**

### Property 8: Preview-Execute Consistency
*For any* operation, the files shown in preview should match the files processed during execution (assuming no external changes).
**Validates: Requirements 7.1, 8.3**

### Property 9: Error Reporting Completeness
*For any* operation with failures, all failed files and their error reasons should be reported.
**Validates: Requirements 8.5, 9.4**

### Property 10: Custom Name Application
*For any* rename operation with a custom name, all renamed files should use the custom name as their base.
**Validates: Requirements 1.2**

## Error Handling

### Error Categories

**1. User Input Errors**
- Invalid directory path
- Empty required fields
- Invalid numeric values

**Response:** Display clear error message, prevent operation

**2. Permission Errors**
- Cannot read directory
- Cannot access file
- Cannot write/rename/delete

**Response:** Skip item, continue processing, report in errors list

**3. File System Errors**
- File not found (deleted externally)
- Disk full
- Path too long

**Response:** Skip item, continue processing, report in errors list

**4. Network Errors**
- Connection timeout
- Server unavailable

**Response:** Display error message, allow retry

### Error Handling Strategy

```python
try:
    # Attempt operation
    process_file(file)
    success_list.append(file)
except PermissionError as e:
    # Skip and continue
    error_list.append({file: str(e)})
    continue
except Exception as e:
    # Log and report
    log_error(e)
    error_list.append({file: str(e)})
    continue
finally:
    # Always return results
    return {success_list, error_list}
```

## Testing Strategy

### Unit Testing

**Backend Tests:**
- `test_get_file_age_days()` - Verify age calculation
- `test_filter_files()` - Test filtering logic
- `test_rename_with_custom_name()` - Custom naming
- `test_archive_folder_creation()` - Archive folder naming
- `test_permission_error_handling()` - Error recovery

**Frontend Tests:**
- `test_field_visibility()` - Operation-specific fields
- `test_input_validation()` - Form validation
- `test_preview_display()` - File list rendering

### Integration Testing

**API Tests:**
- Test each endpoint with valid inputs
- Test error responses
- Test edge cases (empty directories, no matches)

**End-to-End Tests:**
- Complete rename workflow
- Complete archive workflow
- Complete delete workflow
- Directory browser navigation
- Deep scan functionality

### Property-Based Testing

Using a property-based testing library (e.g., Hypothesis for Python):

**Test Properties:**
1. Sequential numbering produces unique names
2. Filter criteria are applied correctly
3. File extensions are preserved
4. Deep scan finds all files
5. Error handling doesn't crash system

**Configuration:**
- Minimum 100 iterations per property
- Generate random file structures
- Generate random filter criteria
- Verify properties hold for all inputs

### Manual Testing

**Scenarios:**
- Large directories (1000+ files)
- Deep folder hierarchies (10+ levels)
- Files with special characters
- Mixed permissions
- Network drives
- Different operating systems (Windows, Linux, Mac)

## Security Considerations

### Input Validation

- Sanitize directory paths
- Validate numeric inputs
- Prevent path traversal attacks
- Limit file name lengths

### File System Access

- Respect OS permissions
- Don't follow symlinks by default
- Validate paths are within allowed directories
- Handle locked files gracefully

### Data Protection

- No file content is read or transmitted
- Only metadata is processed
- Operations are local to server
- No external network calls

## Performance Considerations

### Optimization Strategies

**1. Lazy Loading**
- Load directories on demand
- Don't scan until preview is requested

**2. Efficient Filtering**
- Filter during iteration, not after
- Skip files early if they don't match

**3. Batch Operations**
- Process files in batches
- Provide progress feedback for large operations

**4. Caching**
- Cache directory listings briefly
- Reuse file info when possible

### Performance Targets

- Preview < 5 seconds for 1000 files
- Rename < 10 seconds for 1000 files
- Archive < 15 seconds for 1000 files
- Deep scan < 30 seconds for 10,000 files

## Deployment

### Requirements

- Python 3.10 or higher
- 100MB disk space
- Network access for web interface
- Read/write permissions for target directories

### Configuration

- Server port: 5000 (configurable)
- Host: 0.0.0.0 (accessible from network)
- Debug mode: Enabled for development
- Max content length: 16MB

### Startup

```bash
# Activate virtual environment
venv\Scripts\activate

# Run server
python web_file_manager.py
```

### Access

- Local: http://localhost:5000
- Network: http://[server-ip]:5000

## Future Enhancements

1. **Undo Functionality** - Reverse operations
2. **Scheduled Operations** - Automated cleanup
3. **File Preview** - View file contents
4. **Batch Directories** - Process multiple directories
5. **Export Settings** - Save/load configurations
6. **Statistics Dashboard** - Usage analytics
7. **Multi-language Support** - Internationalization
8. **Dark Mode** - Theme support
