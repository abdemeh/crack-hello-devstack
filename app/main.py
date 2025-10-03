import os
from colorama import init, Fore, Style
from pyfiglet import Figlet

init(autoreset=True)

def colorize_lines(text: str) -> str:
    colors = [Fore.CYAN, Fore.MAGENTA, Fore.YELLOW, Fore.GREEN, Fore.BLUE, Fore.RED]
    out_lines = []
    for i, line in enumerate(text.splitlines()):
        out_lines.append(colors[i % len(colors)] + line + Style.RESET_ALL)
    return "\n".join(out_lines)

def main():
    # Optional non-interactive mode for "prod": read NAME env if provided
    name = os.environ.get("NAME")
    if not name:
        try:
            name = input(Fore.CYAN + "Write your name: " + Style.RESET_ALL).strip()
        except EOFError:
            name = "HACKER"
    if not name:
        name = "HACKER"

    banner_text = f"HELLO {name.upper()}"
    fig = Figlet(font="ansi_shadow")  # nice retro/crack feel; try "slant","big","doom" too
    ascii_art = fig.renderText(banner_text)

    print(colorize_lines(ascii_art))

if __name__ == "__main__":
    main()
