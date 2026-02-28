# lazy-adb

Stop typing `adb shell pm uninstall --user 0 com.long.package.name.bloatware` manually.

lazy-adb is a fast, terminal-based UI wrapper for ADB. It lets you browse, search, disable, enable, and uninstall Android packages interactively. Built for developers and power users who want to debloat or manage their devices without the hassle of copy-pasting exact package names.

## Requirements

* Python 3
* ADB installed and configured in your system PATH (install via `sudo pacman -S android-tools` if you haven't already).
* An Android device connected with USB Debugging enabled.

## Installation

Clone the repository and install the required Python dependencies:

```bash
git clone https://github.com/Bitodette/lazy-adb.git
cd lazy-adb

# Install requirements
pip install simple-term-menu pyfiglet
```

## Usage

Connect your device, ensure your computer is authorized for USB debugging, and run the script:

```bash
python main.py
```

How to navigate:
1. The script will fetch all installed packages and their current status.
2. An interactive terminal menu will appear. Type anything to start searching for a specific package name.
3. Hit Enter on a package to open the action menu.
4. Choose to Disable, Enable, or Uninstall.

*Tip: It is generally much safer to Disable a system app rather than completely Uninstalling it.*

## Warning

You are messing with system packages. Uninstalling the wrong package can cause bootloops or break core Android functionality. Do your research before removing unfamiliar packages. Any damage, data loss, or unexpected behavior is entirely your own responsibility.
