import subprocess
import sys
from simple_term_menu import TerminalMenu

import pyfiglet


def get_package_status():
    print("Getting list of installed packages and their status...")
    try:
        # Get all packages
        result_all = subprocess.run(
            ["adb", "shell", "pm", "list", "packages"],
            capture_output=True,
            text=True,
            check=True,
        )
        
        # Get disabled packages
        result_disabled = subprocess.run(
            ["adb", "shell", "pm", "list", "packages", "-d"],
            capture_output=True,
            text=True,
            check=True,
        )
        
        all_packages = set()
        for line in result_all.stdout.strip().split('\n'):
            if line.strip():
                package = line.replace("package:", "").strip()
                all_packages.add(package)
        
        disabled_packages = set()
        for line in result_disabled.stdout.strip().split('\n'):
            if line.strip():
                package = line.replace("package:", "").strip()
                disabled_packages.add(package)
        
        # Create package list with status
        package_info = []
        for package in sorted(all_packages):
            status = "DISABLED" if package in disabled_packages else "ENABLED"
            package_info.append((package, status))
        
        return package_info
    except subprocess.CalledProcessError:
        print("Error: Could not retrieve packages. Make sure ADB is installed and your device is connected.")
        sys.exit(1)
    except FileNotFoundError:
        print("Error: ADB not found. Please ensure ADB is installed and added to your PATH.")
        sys.exit(1)

def ensure_device_connected():
    try:
        result = subprocess.run([
            "adb",
            "devices",
        ], capture_output=True, text=True, check=True)
        lines = result.stdout.strip().splitlines()
        connected = []
        for line in lines[1:]:
            if line.strip() and not line.startswith("List of devices"):
                parts = line.split()
                if len(parts) >= 2 and parts[1] == "device":
                    connected.append(parts[0])
        if not connected:
            print("Error: No adb devices connected. Please plug in your device or enable adb.")
            sys.exit(1)
    except subprocess.CalledProcessError:
        print("Error: Unable to query adb devices. Ensure adb is installed and on your PATH.")
        sys.exit(1)


def main():
    banner = pyfiglet.figlet_format("lazy-adb")
    print(banner)
    ensure_device_connected()

    # warning
    print("IMPORTANT: You are about to list and manage packages on the connected device.")
    print("It is generally safer to disable a system app rather than uninstalling it.")
    print("Any damage or unexpected behavior is not my responsibility.")
    choice = input("Proceed and show package list? [y/N]: ")
    if choice.lower() != 'y':
        print("Aborted by user.")
        return

    while True:
        print("\n" + "="*60)
        package_info = get_package_status()
        if not package_info:
            print("No packages found on the device.")
            break

        display_options = []
        for package, status in package_info:
            display_options.append(f"{package} [{status}]")
        
        display_options.append("EXIT")

        print("Select a package to manage:")
        terminal_menu = TerminalMenu(display_options, show_search_hint=True)
        menu_entry_index = terminal_menu.show()

        if menu_entry_index is not None:
            # Check if user selected EXIT
            if menu_entry_index == len(package_info):
                print("Exiting...")
                break
                
            selected_package, status = package_info[menu_entry_index]
            
            # Show action menu based on current status
            if status == "ENABLED":
                actions = ["Uninstall", "Disable", "Back to main menu"]
                action_menu = TerminalMenu(actions, title=f"Actions for {selected_package}:")
                action_index = action_menu.show()
                
                if action_index == 0:  # Uninstall
                    uninstall_package(selected_package)
                elif action_index == 1:  # Disable
                    disable_package(selected_package)
                else:
                    continue  # Go back to main menu
                    
            elif status == "DISABLED":
                actions = ["Enable", "Uninstall", "Back to main menu"]
                action_menu = TerminalMenu(actions, title=f"Actions for {selected_package}:")
                action_index = action_menu.show()
                
                if action_index == 0:  # Enable
                    enable_package(selected_package)
                elif action_index == 1:  # Uninstall
                    uninstall_package(selected_package)
                else:
                    continue  # Go back to main menu
                    
            print("\nPress Enter to continue...")
            input()
        else:
            print("Exiting...")
            break


def uninstall_package(package):
    print(f"Uninstalling package: {package}...")
    try:
        subprocess.run(["adb", "shell", "pm", "uninstall", "--user", "0", package], check=True)
        print(f"Package '{package}' uninstalled successfully.")
    except subprocess.CalledProcessError:
        print(f"Error: Could not uninstall package '{package}'.")


def disable_package(package):
    print(f"Disabling package: {package}...")
    try:
        subprocess.run(["adb", "shell", "pm", "disable-user", "--user", "0", package], check=True)
        print(f"Package '{package}' disabled successfully.")
    except subprocess.CalledProcessError:
        print(f"Error: Could not disable package '{package}'.")


def enable_package(package):
    print(f"Enabling package: {package}...")
    try:
        subprocess.run(["adb", "shell", "pm", "enable", "--user", "0", package], check=True)
        print(f"Package '{package}' enabled successfully.")
    except subprocess.CalledProcessError:
        print(f"Error: Could not enable package '{package}'.")  

if __name__ == "__main__":
    main()
