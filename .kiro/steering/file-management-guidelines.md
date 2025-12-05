# File Management Guidelines

## Project Overview

This is a web-based file management automation system that helps users:
- Rename files with sequential numbering
- Archive old files to timestamped folders
- Delete very old files to free up space

## Development Guidelines

### Code Style
- Use clear, descriptive variable names
- Add comments for complex logic
- Follow Python PEP 8 style guide
- Use ES6+ JavaScript features

### Safety First
- Always validate user input
- Provide preview before destructive operations
- Handle errors gracefully
- Show clear confirmation prompts

### User Experience
- Keep the interface simple and intuitive
- Provide helpful error messages
- Show progress indicators
- Use sensible defaults

## Feature Priorities

1. **Reliability**: Never lose user data
2. **Safety**: Confirm destructive operations
3. **Usability**: Make it easy to use
4. **Performance**: Handle large directories efficiently

## Testing Approach

- Test with various directory structures
- Test with different file types
- Test edge cases (empty folders, locked files, etc.)
- Verify all operations work correctly
