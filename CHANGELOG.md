# Changelog

All notable changes to Mac Cleaner will be documented in this file.

## [1.0.0] - 2025-11-07

### Added
- Initial release of Mac Cleaner
- Dry-run mode for safe preview of cleanup
- System and application cache cleaning
- Browser cache cleaning (Chrome, Firefox, Safari, Edge, Brave)
- Development tool cache cleaning (Xcode, Homebrew, npm, pip, Yarn, Docker, CocoaPods)
- Orphaned application data detection and removal
- Aerial screensaver video cleanup (can save 50GB+)
- iOS backup cleaning (optional)
- Large cache analysis before cleaning
- Detailed size reporting
- 5-second countdown before deletion
- macOS version verification
- Comprehensive error handling
- Smart system file protection

### Features
- Safe by default - dry-run mode
- No external dependencies
- Works on all modern macOS versions
- Detailed progress reporting
- Human-readable file sizes
- Preserves directory structure
- Skips system-protected files gracefully

### Security
- Never touches user documents or personal files
- Verifies macOS before running
- Requires explicit --clean flag for deletion
- Countdown timer before cleanup begins
