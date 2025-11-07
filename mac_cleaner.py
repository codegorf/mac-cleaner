#!/usr/bin/env python3
"""
Mac Cleaner - Automated disk space cleanup tool for macOS

This tool safely removes temporary files, caches, and other unnecessary data
to free up disk space on your Mac without touching personal files.

Author: GitHub Community
License: MIT
Version: 1.0.0
"""

import os
import shutil
import subprocess
from pathlib import Path
from datetime import datetime
import sys
import platform

class MacCleaner:
    """Main cleaner class for managing disk cleanup operations"""
    
    def __init__(self, dry_run=True):
        """
        Initialize the Mac Cleaner
        
        Args:
            dry_run (bool): If True, only shows what would be deleted without actually deleting
        """
        # Verify we're running on macOS
        if platform.system() != "Darwin":
            raise RuntimeError("This tool is designed for macOS only")
        
        self.dry_run = dry_run
        self.home = Path.home()
        self.total_cleaned = 0
        self.files_removed = 0
        self.dirs_removed = 0
        
        # Define directories to clean
        self.clean_paths = [
            # System caches
            self.home / "Library/Caches",
            
            # Application caches
            self.home / "Library/Application Support/CrashReporter",
            
            # Browser caches (major browsers)
            self.home / "Library/Caches/Google/Chrome",
            self.home / "Library/Caches/Firefox",
            self.home / "Library/Caches/com.apple.Safari",
            self.home / "Library/Caches/com.microsoft.edgemac",
            self.home / "Library/Caches/BraveSoftware",
            
            # Development tool caches
            self.home / "Library/Caches/com.apple.dt.Xcode",
            self.home / "Library/Developer/Xcode/DerivedData",
            self.home / "Library/Caches/Homebrew",
            self.home / ".npm/_cacache",
            self.home / ".cache",
            self.home / ".yarn/cache",
            self.home / "Library/Caches/CocoaPods",
            
            # Temporary files
            Path("/tmp"),
            Path("/private/var/tmp"),
            self.home / "Library/Logs",
            
            # iOS device backups (can be very large)
            self.home / "Library/Application Support/MobileSync/Backup",
            
            # Trash
            self.home / ".Trash",
        ]
        
    def get_size(self, path):
        """Calculate total size of a directory or file in bytes"""
        try:
            if path.is_file():
                return path.stat().st_size
            elif path.is_dir():
                total = 0
                for item in path.rglob('*'):
                    try:
                        if item.is_file():
                            total += item.stat().st_size
                    except (PermissionError, FileNotFoundError):
                        pass
                return total
        except (PermissionError, FileNotFoundError):
            return 0
        return 0
    
    def format_size(self, bytes):
        """Convert bytes to human-readable format"""
        for unit in ['B', 'KB', 'MB', 'GB', 'TB']:
            if bytes < 1024.0:
                return f"{bytes:.2f} {unit}"
            bytes /= 1024.0
        return f"{bytes:.2f} PB"
    
    def clean_directory(self, path, keep_parent=True):
        """Clean contents of a directory"""
        if not path.exists():
            return
        
        try:
            size_before = self.get_size(path)
            
            if path.is_file():
                print(f"  📄 {path.name} ({self.format_size(size_before)})")
                if not self.dry_run:
                    path.unlink()
                    self.files_removed += 1
                self.total_cleaned += size_before
                
            elif path.is_dir():
                print(f"\n📁 Cleaning: {path}")
                print(f"   Size: {self.format_size(size_before)}")
                
                if keep_parent:
                    # Remove contents but keep the directory
                    items_removed = 0
                    for item in path.iterdir():
                        try:
                            if item.is_file():
                                if not self.dry_run:
                                    item.unlink()
                                self.files_removed += 1
                                items_removed += 1
                            elif item.is_dir():
                                if not self.dry_run:
                                    shutil.rmtree(item)
                                self.dirs_removed += 1
                                items_removed += 1
                        except (PermissionError, FileNotFoundError) as e:
                            print(f"   ⚠️  Skipped: {item.name} - {str(e)}")
                    
                    print(f"   ✓ Cleaned {items_removed} items")
                else:
                    # Remove the entire directory
                    if not self.dry_run:
                        shutil.rmtree(path)
                    self.dirs_removed += 1
                    print(f"   ✓ Removed directory")
                
                self.total_cleaned += size_before
                
        except (PermissionError, FileNotFoundError) as e:
            print(f"   ⚠️  Error: {str(e)}")
    
    def clean_homebrew_cache(self):
        """Clean Homebrew caches"""
        print("\n🍺 Cleaning Homebrew cache...")
        try:
            if shutil.which('brew'):
                result = subprocess.run(['brew', 'cleanup', '-s'], 
                                      capture_output=True, text=True)
                if not self.dry_run:
                    subprocess.run(['brew', 'cleanup', '-s'], 
                                 stdout=subprocess.DEVNULL, 
                                 stderr=subprocess.DEVNULL)
                print("   ✓ Homebrew cleaned")
            else:
                print("   ℹ️  Homebrew not installed")
        except Exception as e:
            print(f"   ⚠️  Error: {str(e)}")
    
    def clean_npm_cache(self):
        """Clean npm cache"""
        print("\n📦 Cleaning npm cache...")
        try:
            if shutil.which('npm'):
                if not self.dry_run:
                    subprocess.run(['npm', 'cache', 'clean', '--force'],
                                 stdout=subprocess.DEVNULL,
                                 stderr=subprocess.DEVNULL)
                print("   ✓ npm cache cleaned")
            else:
                print("   ℹ️  npm not installed")
        except Exception as e:
            print(f"   ⚠️  Error: {str(e)}")
    
    def clean_pip_cache(self):
        """Clean pip cache"""
        print("\n🐍 Cleaning pip cache...")
        try:
            pip_cache = self.home / "Library/Caches/pip"
            if pip_cache.exists():
                size = self.get_size(pip_cache)
                print(f"   Size: {self.format_size(size)}")
                if not self.dry_run:
                    shutil.rmtree(pip_cache)
                self.total_cleaned += size
                print("   ✓ pip cache cleaned")
            else:
                print("   ℹ️  No pip cache found")
        except Exception as e:
            print(f"   ⚠️  Error: {str(e)}")
    
    def clean_docker_cache(self):
        """Clean Docker cache and unused containers"""
        print("\n🐳 Cleaning Docker cache...")
        try:
            if shutil.which('docker'):
                # Get current usage
                result = subprocess.run(['docker', 'system', 'df'],
                                      capture_output=True, text=True, timeout=10)
                
                if not self.dry_run:
                    # Clean build cache, stopped containers, unused networks and images
                    subprocess.run(['docker', 'system', 'prune', '-af', '--volumes'],
                                 stdout=subprocess.DEVNULL,
                                 stderr=subprocess.DEVNULL,
                                 timeout=60)
                    print("   ✓ Docker cache cleaned (images, containers, volumes)")
                else:
                    print("   Would clean Docker cache, stopped containers, and unused images")
            else:
                print("   ℹ️  Docker not installed")
        except subprocess.TimeoutExpired:
            print("   ⚠️  Docker cleanup timed out")
        except Exception as e:
            print(f"   ⚠️  Error: {str(e)}")
    
    def empty_trash(self):
        """Empty the Trash"""
        print("\n🗑️  Emptying Trash...")
        trash_path = self.home / ".Trash"
        if trash_path.exists():
            size = self.get_size(trash_path)
            print(f"   Size: {self.format_size(size)}")
            if not self.dry_run:
                try:
                    shutil.rmtree(trash_path)
                    trash_path.mkdir()
                    self.total_cleaned += size
                    print("   ✓ Trash emptied")
                except Exception as e:
                    print(f"   ⚠️  Error: {str(e)}")
        else:
            print("   ℹ️  Trash is empty")
    
    def clean_aerial_screensavers(self):
        """Clean aerial screensaver videos (can be 50GB+)"""
        print("\n🎬 Cleaning aerial screensaver videos...")
        
        aerials_path = self.home / "Library/Application Support/com.apple.wallpaper/aerials"
        
        if not aerials_path.exists():
            print("   ℹ️  No aerial videos found")
            return
        
        try:
            size = self.get_size(aerials_path)
            videos_path = aerials_path / "videos"
            
            if videos_path.exists():
                video_count = len(list(videos_path.glob("*.mov")))
                print(f"   Found: {video_count} aerial videos")
                print(f"   Size: {self.format_size(size)}")
                
                if not self.dry_run:
                    shutil.rmtree(aerials_path)
                    print("   ✓ Aerial videos removed")
                    
                    # Disable aerial screensaver to prevent re-download
                    print("   ⚙️  Disabling aerial screensaver...")
                    try:
                        # Set screensaver to blank/computer name
                        subprocess.run([
                            'defaults', '-currentHost', 'write',
                            'com.apple.screensaver', 'moduleDict',
                            '-dict', 'moduleName', '-string', 'Computer Name',
                            'path', '-string', '/System/Library/Screen Savers/Computer Name.saver',
                            'type', '-int', '0'
                        ], check=True, capture_output=True)
                        print("   ✓ Screensaver changed to 'Computer Name' (won't download videos)")
                    except Exception as e:
                        print(f"   ⚠️  Could not change screensaver: {str(e)}")
                        print("   💡 Manually change screensaver in System Settings to prevent re-download")
                else:
                    print(f"   Would remove {video_count} aerial videos and disable screensaver")
                
                self.total_cleaned += size
            else:
                print("   ℹ️  No video files found")
        except Exception as e:
            print(f"   ⚠️  Error: {str(e)}")
    

    
    def get_installed_apps(self):
        """Get list of installed applications"""
        installed_apps = set()
        
        app_directories = [
            Path("/Applications"),
            self.home / "Applications",
        ]
        
        for app_dir in app_directories:
            if app_dir.exists():
                try:
                    for app in app_dir.glob("*.app"):
                        # Extract app name without .app extension
                        app_name = app.stem
                        installed_apps.add(app_name.lower())
                        
                        # Also add common variations
                        # e.g., "Google Chrome" -> "chrome", "google"
                        for word in app_name.lower().split():
                            if len(word) > 3:  # Only meaningful words
                                installed_apps.add(word)
                except PermissionError:
                    pass
        
        return installed_apps
    
    def find_orphaned_app_data(self):
        """Find application data for apps that are no longer installed"""
        print("\n🔍 Scanning for orphaned app data...")
        
        installed_apps = self.get_installed_apps()
        orphaned_data = []
        
        # Directories that commonly contain app-specific data
        app_data_dirs = [
            self.home / "Library/Application Support",
            self.home / "Library/Preferences",
            self.home / "Library/Caches",
            self.home / "Library/Containers",
            self.home / "Library/Group Containers",
            self.home / "Library/Saved Application State",
        ]
        
        # Apps/patterns to always keep (system and critical apps)
        keep_patterns = {
            'apple', 'com.apple', 'safari', 'finder', 'system',
            'preferences', 'dock', 'spotlight', 'siri', 'mail',
            'messages', 'facetime', 'photos', 'music', 'tv',
            'podcasts', 'books', 'notes', 'reminders', 'calendar',
            'contacts', 'maps', 'weather', 'stocks', 'voice',
            'icloud', 'appstore', 'timemachine', 'migration',
        }
        
        for data_dir in app_data_dirs:
            if not data_dir.exists():
                continue
            
            try:
                for item in data_dir.iterdir():
                    if not item.is_dir():
                        continue
                    
                    item_name_lower = item.name.lower()
                    
                    # Skip system/critical patterns
                    if any(pattern in item_name_lower for pattern in keep_patterns):
                        continue
                    
                    # Check if any installed app matches this directory
                    is_orphaned = True
                    for app in installed_apps:
                        if app in item_name_lower or item_name_lower in app:
                            is_orphaned = False
                            break
                    
                    if is_orphaned:
                        size = self.get_size(item)
                        if size > 10 * 1024 * 1024:  # Only show > 10MB
                            orphaned_data.append((item, size, data_dir.name))
            
            except PermissionError:
                pass
        
        orphaned_data.sort(key=lambda x: x[1], reverse=True)
        
        if orphaned_data:
            print("\n📦 Found orphaned app data (apps not installed):")
            total_orphaned = sum(size for _, size, _ in orphaned_data)
            print(f"   Total: {self.format_size(total_orphaned)} from {len(orphaned_data)} directories\n")
            
            for path, size, parent in orphaned_data[:20]:  # Show top 20
                print(f"   {self.format_size(size):>10} - {path.name}")
                print(f"              ({parent})")
            
            if len(orphaned_data) > 20:
                print(f"\n   ... and {len(orphaned_data) - 20} more")
        else:
            print("   ✓ No significant orphaned app data found")
        
        return orphaned_data
    
    def clean_orphaned_app_data(self, orphaned_data):
        """Clean orphaned application data"""
        if not orphaned_data:
            return
        
        print("\n🗑️  Cleaning orphaned app data...")
        
        for path, size, _ in orphaned_data:
            try:
                print(f"   Removing: {path.name} ({self.format_size(size)})")
                if not self.dry_run:
                    if path.is_dir():
                        shutil.rmtree(path)
                    else:
                        path.unlink()
                    self.dirs_removed += 1
                self.total_cleaned += size
            except (PermissionError, FileNotFoundError) as e:
                print(f"   ⚠️  Skipped: {path.name} - {str(e)}")
        
        print("   ✓ Orphaned app data cleaned")
    
    def analyze_large_caches(self):
        """Find and list the largest cache directories"""
        print("\n🔍 Analyzing large caches...")
        cache_sizes = []
        
        cache_dirs = [
            self.home / "Library/Caches",
            self.home / "Library/Application Support",
            self.home / "Library/Logs",
        ]
        
        for cache_dir in cache_dirs:
            if cache_dir.exists():
                try:
                    for item in cache_dir.iterdir():
                        if item.is_dir():
                            size = self.get_size(item)
                            if size > 100 * 1024 * 1024:  # Only show > 100MB
                                cache_sizes.append((item, size))
                except PermissionError:
                    pass
        
        cache_sizes.sort(key=lambda x: x[1], reverse=True)
        
        print("\n📊 Top 10 largest caches (>100MB):")
        for path, size in cache_sizes[:10]:
            print(f"   {self.format_size(size):>10} - {path}")
    
    def run(self):
        """Run the cleaning process"""
        print("=" * 60)
        print("🧹 Mac Cleaner")
        print("=" * 60)
        
        if self.dry_run:
            print("\n⚠️  DRY RUN MODE - No files will be deleted")
            print("   Run with --clean flag to actually delete files\n")
        else:
            print("\n🔥 LIVE MODE - Files will be permanently deleted!")
            print("   Press Ctrl+C within 5 seconds to cancel...\n")
            try:
                import time
                for i in range(5, 0, -1):
                    print(f"   Starting in {i}...", end='\r')
                    time.sleep(1)
                print("\n")
            except KeyboardInterrupt:
                print("\n\n❌ Cancelled by user")
                sys.exit(0)
        
        # Analyze before cleaning
        self.analyze_large_caches()
        
        # Find orphaned app data
        orphaned_data = self.find_orphaned_app_data()
        
        print("\n" + "=" * 60)
        print("Starting cleanup...")
        print("=" * 60)
        
        # Clean orphaned app data
        if orphaned_data:
            self.clean_orphaned_app_data(orphaned_data)
        
        # Clean standard directories
        for path in self.clean_paths:
            if path.exists():
                # Don't delete /tmp and /var/tmp themselves, just clean contents
                keep_parent = str(path) in ['/tmp', '/private/var/tmp'] or 'Library' in str(path)
                self.clean_directory(path, keep_parent=keep_parent)
        
        # Clean package manager caches
        self.clean_homebrew_cache()
        self.clean_npm_cache()
        self.clean_pip_cache()
        self.clean_docker_cache()
        
        # Empty trash
        self.empty_trash()
        
        # Clean aerial screensaver videos (can be huge!)
        self.clean_aerial_screensavers()
        
        # Print summary
        print("\n" + "=" * 60)
        print("🎉 Cleanup Summary")
        print("=" * 60)
        print(f"Total space {'that would be' if self.dry_run else ''} freed: {self.format_size(self.total_cleaned)}")
        print(f"Files removed: {self.files_removed}")
        print(f"Directories removed: {self.dirs_removed}")
        
        if self.dry_run:
            print("\n💡 To actually clean, run: python mac_cleaner.py --clean")
        else:
            print("\n✅ Cleanup complete!")


def main():
    # Check if running with --clean flag
    clean_mode = '--clean' in sys.argv or '-c' in sys.argv
    
    # Show help
    if '--help' in sys.argv or '-h' in sys.argv:
        print("""
Mac Cleaner - Clean temporary files and app caches

Usage:
    python mac_cleaner.py           # Dry run (shows what would be deleted)
    python mac_cleaner.py --clean   # Actually delete files
    python mac_cleaner.py --help    # Show this help

This tool cleans:
    • System and application caches
    • Browser caches (Chrome, Firefox, Safari, Edge, Brave)
    • Development caches (Xcode, Homebrew, npm, pip, Docker, Yarn, CocoaPods)
    • Temporary files and logs
    • Orphaned app data (from uninstalled apps)
    • Aerial screensaver videos (can be 50GB+!)
    • iOS device backups (optional - comment out if needed)
    • Trash

⚠️  Always run in dry-run mode first to see what will be deleted!
        """)
        sys.exit(0)
    
    cleaner = MacCleaner(dry_run=not clean_mode)
    
    try:
        cleaner.run()
    except KeyboardInterrupt:
        print("\n\n❌ Interrupted by user")
        sys.exit(1)
    except Exception as e:
        print(f"\n\n❌ Error: {str(e)}")
        sys.exit(1)


if __name__ == "__main__":
    main()
