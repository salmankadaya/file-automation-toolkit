# Project Context

## Project Name
File Management Automation System

## Purpose
A web-based application that automates boring file management tasks including renaming, archiving, and deleting files based on age and name patterns.

## Technology Stack

### Backend
- **Framework**: Flask 3.0.0
- **Language**: Python 3.10+
- **Libraries**: 
  - pathlib for file operations
  - datetime for date handling
  - shutil for file moving

### Frontend
- **HTML5** with semantic markup
- **CSS3** with modern features (Grid, Flexbox, Animations)
- **Vanilla JavaScript** (ES6+)
- **No external dependencies** - pure web technologies

## Architecture

### Backend Structure
```
web_file_manager.py
├── Flask app configuration
├── API endpoints
│   ├── /api/browse-directory (directory browsing)
│   ├── /api/preview-files (file preview)
│   ├── /api/rename-files (rename operation)
│   ├── /api/archive-files (archive operation)
│   └── /api/delete-files (delete operation)
└── Helper functions
    ├── get_file_age_days()
    ├── get_file_info()
    └── filter_files()
```

### Frontend Structure
```
templates/index.html
├── Styles (embedded CSS)
├── HTML structure
│   ├── Operation selection cards
│   ├── Configuration form
│   ├── Preview section
│   ├── Results section
│   └── Directory browser modal
└── JavaScript functions
    ├── Operation management
    ├── File preview
    ├── Operation execution
    └── Directory browsing
```

## Key Features

1. **Visual Directory Browser**
   - Navigate folders by clicking
   - See available drives (Windows)
   - Parent folder navigation
   - Permission indicators

2. **File Operations**
   - Rename with sequential numbering
   - Archive to timestamped folders
   - Delete permanently

3. **Filtering Options**
   - Filter by file name pattern
   - Filter by file age (days)
   - Custom starting numbers for rename

4. **Safety Features**
   - Preview before action
   - Confirmation prompts
   - Error handling
   - Detailed results

## File Locations

- **Main server**: `web_file_manager.py`
- **Web interface**: `templates/index.html`
- **CLI version**: `file_manager.py`
- **Dependencies**: `requirements.txt`
- **Launcher**: `start_server.bat`
- **Documentation**: Multiple .md files

## Environment

- **Virtual Environment**: `venv/`
- **Python Version**: 3.10+
- **Server Port**: 5000
- **Host**: 0.0.0.0 (accessible from network)

## Development Workflow

1. Activate virtual environment
2. Run `python web_file_manager.py`
3. Access at `http://localhost:5000`
4. Make changes and test
5. Server auto-reloads in debug mode
