import sys
from pathlib import Path
from colorama import Fore, Style, init

def color_directory(path: str) -> None:
    """
    Print the directory contents with colored output.
    Directories are printed in blue, files in green.
    """
    p = Path(path)
    if not p.is_dir():
        print(f"{Fore.RED}Error: {path} is not a directory.{Style.RESET_ALL}")
        return

    for item in p.iterdir():
        if item.is_dir():
            print(f"{Fore.BLUE}{item.name}/ {Style.RESET_ALL}")
        else:
            print(f"{Fore.GREEN}{item.name} {Style.RESET_ALL}")

if __name__ == "__main__":
    init(autoreset=True)  # Initialize colorama
    directory_path = sys.argv[1] if len(sys.argv) > 1 else "."
    color_directory(directory_path)
