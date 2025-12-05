# 🚀 File Automation Toolkit

> "I hate manually renaming hundreds of files and cleaning up my Downloads folder, so I built this."

A powerful web-based file management automation system that handles boring, repetitive file tasks. Built with Flask and vanilla JavaScript, featuring both CLI and web interfaces.

[![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![Flask](https://img.shields.io/badge/Flask-3.0.0-green.svg)](https://flask.palletsprojects.com/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

## ✨ Features

### 🎯 Three Powerful Operations

1. **📝 Bulk Rename** - Add sequential numbering to files with custom naming
   - `photo.jpg` → `vacation_001.jpg`
   - Preserve file extensions automatically
   - Custom naming patterns

2. **📦 Smart Archive** - Move old files to timestamped folders
   - Archive files older than X days
   - Creates organized `archive_YYYYMMDD_HHMMSS` folders
   - Keeps directories clean

3. **🗑️ Safe Delete** - Free up disk space intelligently
   - Delete files older than specified age
   - Shows space freed in MB
   - Confirmation prompts for safety

### 🌟 Advanced Features

- **🔍 Deep Scan** - Recursively process all subdirectories
- **📂 Visual Directory Browser** - No more typing paths!
- **👁️ Preview Mode** - See what will happen before executing
- **🎯 Smart Filtering** - Filter by name pattern and file age
- **⚡ Batch Processing** - Handle thousands of files efficiently
- **🛡️ Error Recovery** - Continues processing even if some files fail
- **📊 Detailed Results** - See exactly what happened

## 🚀 Quick Start

### Prerequisites

- Python 3.10 or higher
- pip (Python package manager)

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/salmankadaya/file-automation-toolkit.git
   cd file-automation-toolkit
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   ```

3. **Activate virtual environment**
   
   **Windows:**
   ```bash
   venv\Scripts\activate
   ```
   
   **Linux/Mac:**
   ```bash
   source venv/bin/activate
   ```

4. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

5. **Run the application**
   
   **Windows (Easy):**
   ```bash
   start_server.bat
   ```
   
   **All Platforms:**
   ```bash
   python web_file_manager.py
   ```

6. **Open your browser**
   ```
   http://localhost:5000
   ```

## 📖 Usage

### Web Interface (Recommended)

The web interface provides an intuitive way to manage your files with visual feedback at every step.

#### Step 1: Choose Your Operation

When you open http://localhost:5000, you'll see three operation cards:

- **📝 Rename Files** - For bulk renaming with sequential numbers
- **📦 Archive Old Files** - For moving old files to archive folders
- **🗑️ Delete Old Files** - For permanently removing old files

Click on any card to select that operation.

#### Step 2: Configure Your Settings

**Directory Selection:**
- **Type the path** directly in the text field, OR
- **Click "📂 Browse"** to use the visual directory browser
  - Navigate by clicking folders
  - Use "⬆️ Parent Folder" to go up one level
  - On Windows, click drive buttons (C:, D:, etc.) to switch drives
  - Click "✅ Select This Folder" when ready

**File Pattern (Optional):**
- Leave empty to process all files
- Enter `.jpg` to process only JPG files
- Enter `report` to process files with "report" in the name
- Enter `2023` to process files with "2023" in the name

**Operation-Specific Settings:**

For **Rename Files**:
- **New File Name (Optional):** Enter a custom name like `vacation` to rename files as `vacation_001.jpg`, `vacation_002.jpg`, etc.
- **Start Numbering From:** Choose starting number (default: 1)

For **Archive Files**:
- **Minimum File Age:** Files older than this many days will be archived (default: 180 days = 6 months)

For **Delete Files**:
- **Minimum File Age:** Files older than this many days will be deleted (default: 365 days = 1 year)

**Deep Scan:**
- ☑️ Check this box to scan all subdirectories recursively
- Leave unchecked to scan only the top-level directory

#### Step 3: Preview Files

Click the **"👁️ Preview Files"** button to see:
- Total number of files that match your criteria
- List of files with details:
  - File name
  - Full path (when deep scan is enabled)
  - File size in MB
  - Last modified date
  - Age in days

**Review carefully!** Make sure the list shows exactly what you want to process.

#### Step 4: Execute Operation

Once you're satisfied with the preview:

1. Click **"✅ Execute Operation"**
2. Read the confirmation dialog
3. Click **"OK"** to proceed or **"Cancel"** to abort

**For Delete operations**, you'll see an extra warning since deletion is permanent.

#### Step 5: View Results

After execution, you'll see:

**Success Summary:**
- Number of files processed
- Operation details

**For Rename:**
- List showing: `old_name.jpg → new_name_001.jpg`

**For Archive:**
- Archive folder name (e.g., `archive_20241205_143022`)
- List of archived files

**For Delete:**
- List of deleted files
- Total space freed in MB

**Errors (if any):**
- Files that couldn't be processed
- Reason for each failure (e.g., permission denied)

#### Tips for Using the Web Interface

- ✅ **Always preview first** - Never execute without previewing
- ✅ **Test on a sample folder** - Try with a few files first
- ✅ **Use filters wisely** - Combine name pattern and age for precision
- ✅ **Enable deep scan carefully** - It processes ALL subdirectories
- ✅ **Check the count** - If preview shows unexpected number, adjust filters
- ✅ **Read error messages** - They tell you exactly what went wrong

### Command Line Interface

For quick automation tasks:

```bash
# Rename all files with sequential numbers
python file_manager.py --rename "C:\Users\YourName\Documents\Photos"

# Archive files older than 6 months
python file_manager.py --archive "C:\Users\YourName\Downloads"

# Delete files older than 1 year (⚠️ permanent!)
python file_manager.py --delete "C:\Temp\OldFiles"
```

## 💡 Real-World Examples with UI Walkthrough

### Example 1: Organize Vacation Photos
**Problem:** 200 photos with random camera names like `IMG_1234.jpg`, `DSC_5678.jpg`

**UI Steps:**
1. Open http://localhost:5000
2. Click **"📝 Rename Files"** card
3. Click **"📂 Browse"** button
4. Navigate to your photos folder and click **"✅ Select This Folder"**
5. In **"File Name Pattern"**, enter: `.jpg`
6. In **"New File Name"**, enter: `vacation`
7. Leave **"Start Numbering From"** as `1`
8. Click **"👁️ Preview Files"**
9. Verify you see all 200 photos listed
10. Click **"✅ Execute Operation"**
11. Confirm the dialog

**Result:** `vacation_001.jpg`, `vacation_002.jpg`, ... `vacation_200.jpg`

**Time Saved:** 2 hours → 30 seconds! ⚡

---

### Example 2: Clean Downloads Folder
**Problem:** Downloads folder with 1,247 files, many over 6 months old

**UI Steps:**
1. Open http://localhost:5000
2. Click **"📦 Archive Old Files"** card
3. Type or browse to: `C:\Users\YourName\Downloads`
4. Leave **"File Name Pattern"** empty (process all files)
5. Set **"Minimum File Age"** to: `180` (6 months)
6. Click **"👁️ Preview Files"**
7. Review the list - you might see 847 old files
8. Click **"✅ Execute Operation"**
9. Confirm the dialog

**Result:** 
- Old files moved to `archive_20241205_143022/`
- Downloads folder now has only 400 recent files
- 3.2 GB organized

**Time Saved:** 1 hour → 1 minute! ⚡

---

### Example 3: Free Up Disk Space (Deep Scan)
**Problem:** C:\Temp folder with nested subdirectories, need to free space

**UI Steps:**
1. Open http://localhost:5000
2. Click **"🗑️ Delete Old Files"** card
3. Type: `C:\Temp`
4. Leave **"File Name Pattern"** empty
5. Set **"Minimum File Age"** to: `365` (1 year)
6. ☑️ **Check "Deep Scan"** to scan all subdirectories
7. Click **"👁️ Preview Files"**
8. Review the list carefully - might show files from many subfolders
9. Click **"✅ Execute Operation"**
10. Read the **WARNING** dialog carefully
11. Confirm deletion

**Result:** 
- Old files deleted from all subdirectories
- 4.1 GB freed
- Recent files preserved

**Time Saved:** 2 hours → 2 minutes! ⚡

---

### Example 4: Organize Project Files (Pattern Matching)
**Problem:** Mixed project folder with various file types, want to rename only PDFs

**UI Steps:**
1. Open http://localhost:5000
2. Click **"📝 Rename Files"** card
3. Browse to: `C:\Projects\Reports`
4. In **"File Name Pattern"**, enter: `.pdf`
5. In **"New File Name"**, enter: `report`
6. Set **"Start Numbering From"** to: `1`
7. Click **"👁️ Preview Files"**
8. Verify only PDF files are listed
9. Click **"✅ Execute Operation"**

**Result:** 
- Only PDFs renamed: `report_001.pdf`, `report_002.pdf`, etc.
- Other files (`.docx`, `.xlsx`) untouched

**Time Saved:** 30 minutes → 15 seconds! ⚡

## 📁 Project Structure

```
file-automation-toolkit/
├── web_file_manager.py      # Flask web server
├── file_manager.py           # CLI version
├── requirements.txt          # Python dependencies
├── start_server.bat          # Windows launcher
├── templates/
│   └── index.html           # Web interface
├── .kiro/
│   ├── specs/               # Complete specifications
│   ├── steering/            # Development guidelines
│   └── context/             # Project documentation
└── docs/                    # User guides and documentation
```

## 🛡️ Safety Features

- ✅ **Preview Before Action** - Always see what will happen
- ✅ **Confirmation Prompts** - Extra warnings for destructive operations
- ✅ **Error Recovery** - Continues processing if some files fail
- ✅ **Detailed Logging** - Know exactly what happened
- ✅ **Permission Handling** - Skips inaccessible files gracefully
- ✅ **Extension Preservation** - Never changes file types

## 🎯 Use Cases

- **Photographers** - Organize thousands of photos
- **Content Creators** - Manage video/audio files
- **Developers** - Clean up old project files
- **Students** - Organize assignments and downloads
- **Anyone** - Automate boring file management tasks!

## 📚 Documentation

- **[QUICK_START.md](QUICK_START.md)** - Get started in 2 minutes
- **[USER_GUIDE.md](USER_GUIDE.md)** - Complete user manual
- **[WEB_README.md](WEB_README.md)** - Technical documentation
- **[DEEP_SCAN_FEATURE.md](DEEP_SCAN_FEATURE.md)** - Deep scan guide
- **[.kiro/specs/](/.kiro/specs/)** - Full specifications

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 🐛 Troubleshooting

### Server Won't Start
- Check port 5000 is available
- Verify Flask is installed: `pip list | grep Flask`
- Try: `python -m flask --version`

### Can't Access Directory
- Verify path is correct
- Check read/write permissions
- Use absolute paths

### No Files Found
- Remove name pattern filter
- Lower age threshold
- Check directory contains files
- Try enabling deep scan

### Browser Can't Connect
- Verify server is running
- Try `http://127.0.0.1:5000`
- Check firewall settings

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- Built with [Flask](https://flask.palletsprojects.com/)
- Developed using [Kiro IDE](https://kiro.ai/)
- Follows spec-driven development methodology

## 📧 Contact

Salman Kadaya - [@salmankadaya](https://github.com/salmankadaya)

Project Link: [https://github.com/salmankadaya/file-automation-toolkit](https://github.com/salmankadaya/file-automation-toolkit)

---

**⭐ If this project helped you, please give it a star!**
