# Contributing to Mac Cleaner

Thank you for considering contributing to Mac Cleaner! 🎉

## How to Contribute

### Reporting Bugs

If you find a bug, please create an issue with:
- Your macOS version
- Python version (`python3 --version`)
- Steps to reproduce the issue
- Expected vs actual behavior
- Any error messages

### Suggesting Enhancements

We welcome suggestions for:
- New cache/temp locations to clean
- Performance improvements
- Better error handling
- Documentation improvements

### Pull Requests

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Make your changes
4. Test thoroughly on macOS
5. Commit your changes (`git commit -m 'Add amazing feature'`)
6. Push to the branch (`git push origin feature/amazing-feature`)
7. Open a Pull Request

### Code Style

- Follow PEP 8 style guidelines
- Add docstrings to new functions
- Keep functions focused and modular
- Add comments for complex logic
- Test in both dry-run and clean modes

### Testing

Before submitting a PR, please test:
1. Dry-run mode works correctly
2. Clean mode works as expected
3. No personal data is hardcoded
4. Error handling works for missing directories
5. The script exits gracefully on errors

### Adding New Cleaning Targets

When adding new directories to clean:
1. Verify they only contain cache/temporary data
2. Test that cleaning them doesn't break applications
3. Add appropriate comments explaining what's being cleaned
4. Consider if it should be optional (like iOS backups)

## Questions?

Feel free to open an issue for any questions!

Thank you for helping make Mac Cleaner better! 🚀
