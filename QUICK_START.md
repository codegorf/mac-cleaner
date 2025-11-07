# Quick Setup Guide for Mac Cleaner

## For First-Time Users

### Step 1: Download
```bash
# Clone the repository
git clone https://github.com/codegorf/mac-cleaner.git
cd mac-cleaner
```

Or download the ZIP file from GitHub and extract it.

### Step 2: Test Run (Dry-Run)
```bash
# This shows what would be deleted WITHOUT deleting anything
python3 mac_cleaner.py
```

Review the output carefully. You'll see:
- Large caches detected
- Total space that would be freed
- List of directories that would be cleaned

### Step 3: Clean (Optional)
If you're happy with what will be deleted:
```bash
# This will actually delete files after a 5-second countdown
python3 mac_cleaner.py --clean
```

### Step 4: Check Your Free Space
```bash
# Check how much space you freed
df -h /
```

## Common First-Time Questions

**Q: Will this delete my files?**  
A: No! It only deletes caches and temporary data. Your documents, photos, and apps are safe.

**Q: Can I undo this?**  
A: Caches cannot be restored, but apps will recreate them as needed. This is normal and safe.

**Q: How often should I run this?**  
A: Monthly is recommended, or whenever you're running low on disk space.

**Q: What if I see errors?**  
A: Permission errors are normal for system-protected files. The script skips them safely.

## Tips for Best Results

1. **Close applications** before running (optional, but can free more space)
2. **Empty Trash** manually first
3. **Run in dry-run mode** first to see what will be deleted
4. **Review large caches** - some might be apps you no longer use

## Need Help?

- Read the full [README.md](README.md)
- Check [Common Issues](README.md#troubleshooting)
- [Open an issue](https://github.com/codegorf/mac-cleaner/issues) on GitHub

---

**That's it! Enjoy your newly freed disk space! 🎉**
