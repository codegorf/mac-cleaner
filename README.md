# Mac Cleaner 🧹

![Platform](https://img.shields.io/badge/platform-macOS-lightgrey)
![Python](https://img.shields.io/badge/python-3.6+-blue)
![License](https://img.shields.io/badge/license-MIT-green)

A powerful Python script to automatically clean up your Mac by removing temporary files, caches, and other unnecessary data. Perfect for Macs with limited storage space!

## ✨ Features

- **🛡️ Safe by Default**: Runs in dry-run mode first to show what will be deleted
- **📊 Smart Analysis**: Shows the largest caches before cleaning
- **💪 Comprehensive Cleaning**: Targets multiple cache and temp locations
- **📏 Size Reporting**: Shows exactly how much space you'll free up
- **🎯 Selective**: Only cleans caches and temporary data - never touches your personal files
- **🚀 Fast & Efficient**: Multi-gigabyte cleanups in seconds
- **🔍 Orphan Detection**: Finds and removes data from uninstalled applications

## 🗑️ What Gets Cleaned

### System & Application Caches
- System caches (`~/Library/Caches`)
- Application crash reports
- Log files
- Saved application states

### Browser Caches
- Google Chrome
- Firefox
- Safari
- Microsoft Edge
- Brave Browser

### Development Tools
- Xcode DerivedData and caches
- Homebrew cache
- npm/Yarn cache
- pip (Python) cache
- Docker containers, images, and cache
- CocoaPods cache

### Other Space Hogs
- Temporary files (`/tmp`, `/private/var/tmp`)
- **Aerial screensaver videos** (can be 50GB+!)
- iOS device backups *(optional - easily disabled)*
- Orphaned app data from uninstalled applications
- Trash

## 📋 Requirements

- **macOS** (any recent version)
- **Python 3.6+** (pre-installed on macOS)
- No external dependencies needed!

## 🚀 Quick Start

### 1. Download the Script

```bash
git clone https://github.com/codegorf/mac-cleaner.git
cd mac-cleaner
```

### 2. Make it Executable (Optional)

```bash
chmod +x mac_cleaner.py
```

### 3. Run Dry-Run Mode (Recommended First Step)

Always run in dry-run mode first to see what will be deleted:

```bash
python3 mac_cleaner.py
```

This will:
- ✅ Show you all the large caches (>100MB)
- ✅ Calculate how much space would be freed
- ✅ List all directories that would be cleaned
- ✅ **Not delete anything**

### 4. Actually Clean

Once you're comfortable with what will be deleted:

```bash
python3 mac_cleaner.py --clean
```

This will:
- ⚠️ Give you a 5-second countdown to cancel
- 🗑️ Permanently delete caches and temporary files
- 📊 Show progress and final summary

## 📖 Usage

```bash
python3 mac_cleaner.py           # Dry run (shows what would be deleted)
python3 mac_cleaner.py --clean   # Actually delete files
python3 mac_cleaner.py --help    # Show help message
```

## 📸 Example Output

```
============================================================
🧹 Mac Cleaner
============================================================

⚠️  DRY RUN MODE - No files will be deleted
   Run with --clean flag to actually delete files

🔍 Analyzing large caches...

📊 Top 10 largest caches (>100MB):
     49.15 GB - ~/Library/Application Support/com.apple.wallpaper
      2.34 GB - ~/Library/Caches/Google/Chrome
      1.87 GB - ~/Library/Developer/Xcode/DerivedData
   850.23 MB - ~/Library/Caches/Homebrew
   ...

🔍 Scanning for orphaned app data...

� Found orphaned app data (apps not installed):
   Total: 5.25 GB from 13 directories
   
   1.60 GB - Steam
   1.19 GB - Battle.net
   ...

============================================================
🎉 Cleanup Summary
============================================================
Total space that would be freed: 58.92 GB
Files removed: 3,456
Directories removed: 89

💡 To actually clean, run: python3 mac_cleaner.py --clean
```

## 🛡️ Safety Features

1. **Dry-run by default**: Must explicitly use `--clean` to delete files
2. **5-second countdown**: Gives you time to cancel before deletion starts
3. **macOS verification**: Only runs on macOS systems
4. **Error handling**: Skips files/folders that can't be accessed (system-protected)
5. **No document deletion**: Only targets caches and temporary data
6. **Preserves directory structure**: Keeps parent directories intact
7. **Smart filtering**: Protects system-critical applications

## ⚙️ Customization

### Disable iOS Backup Cleaning

If you need your iOS device backups, edit `mac_cleaner.py` and comment out this line:

```python
# self.home / "Library/Application Support/MobileSync/Backup",
```

### Add Custom Paths

You can add your own directories to clean by editing the `clean_paths` list:

```python
self.clean_paths = [
    # Add your custom paths here
    self.home / "your/custom/cache/path",
    # ... existing paths
]
```

### Keep Aerial Screensavers

If you want to keep the aerial screensaver videos, the script will detect and report them but you can skip that section when prompted.

## 🤔 Common Questions

### Is this safe?

Yes! The script:
- Only deletes caches and temporary files
- Won't touch your documents, photos, or personal files
- Runs in dry-run mode by default
- Skips system-protected files automatically

### How much space can I expect to free?

Typical results:
- **Light users**: 5-15 GB
- **Heavy users**: 20-50 GB
- **Developers**: 50-100+ GB (especially with Xcode, Docker, aerial videos)

### Will this delete my apps?

No! It only removes:
- Cache files (apps will regenerate them)
- Temporary files
- Data from apps you've already uninstalled

### Can I undo the cleanup?

Caches cannot be restored, but they're meant to be temporary. Applications will recreate needed caches automatically.

## 🐛 Troubleshooting

### "Permission Denied" Errors

Some system caches require admin privileges. These are automatically skipped and are usually system-protected for a reason. If you really need to clean them:

```bash
sudo python3 mac_cleaner.py --clean
```

**⚠️ Warning**: Only use sudo if you understand what you're doing!

### "Command Not Found" for brew/npm/docker

The script checks if these tools are installed and skips them if not present. This is normal if you don't use these tools.

### Space Not Freed Immediately

Some space (especially from system snapshots) may take a few minutes to show as freed in Finder. This is normal macOS behavior.

## 📅 Maintenance Tips

- **Run monthly**: Schedule regular cleanups for best results
- **Before major updates**: Free up space before macOS updates
- **Check cloud sync**: Ensure cloud services aren't re-downloading cleaned files
- **Monitor large apps**: Use the analysis feature to identify space hogs

## 🤝 Contributing

Contributions are welcome! Feel free to:
- Report bugs
- Suggest new cleaning targets
- Improve documentation
- Submit pull requests

## 📄 License

MIT License - feel free to use and modify!

## ⚠️ Disclaimer

**Use at your own risk!**

Always run in dry-run mode first. While this script is designed to be safe and only targets caches and temporary files, bugs can happen. Make sure you have backups of important data.

The authors are not responsible for any data loss. You are responsible for reviewing what will be deleted before running in clean mode.

## 🌟 Support

If this tool helped you, please:
- ⭐ Star the repository
- 🐛 Report any issues
- 📢 Share with others who might find it useful
- 💖 [Buy me a coffee](https://www.paypal.com/donate/?hosted_button_id=GWNNU5ES96FS6) (PayPal donation)

---

**Made with ❤️ for the Mac community**
