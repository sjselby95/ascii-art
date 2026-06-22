import pyfiglet
import colorama
from colorama import Fore, Style
import random
import sys

colorama.init()

COLORS = {
    "red":     Fore.RED,
    "green":   Fore.GREEN,
    "yellow":  Fore.YELLOW,
    "blue":    Fore.BLUE,
    "magenta": Fore.MAGENTA,
    "cyan":    Fore.CYAN,
    "white":   Fore.WHITE,
}

FONTS = [
    "banner3-D", "big", "block", "bubble", "bulbhead",
    "digital", "doom", "epic", "larry3d", "lean",
    "mini", "poison", "puffy", "roman", "shadow",
    "slant", "small", "speed", "standard", "starwars",
    "stop", "thick", "thin", "3-d", "3x5",
]

def print_header():
    header = pyfiglet.figlet_format("ASCII ART", font="small")
    print(Fore.CYAN + header + Style.RESET_ALL)
    print(Fore.WHITE + "  Type text to render it. Commands: fonts | color <name> | font <name> | rainbow | random | quit\n" + Style.RESET_ALL)

def colorize_rainbow(text):
    rainbow = [Fore.RED, Fore.YELLOW, Fore.GREEN, Fore.CYAN, Fore.BLUE, Fore.MAGENTA]
    result = ""
    color_idx = 0
    for ch in text:
        if ch != " " and ch != "\n":
            result += rainbow[color_idx % len(rainbow)] + ch
            color_idx += 1
        else:
            result += ch
    return result + Style.RESET_ALL

def render(text, font, color, rainbow):
    try:
        art = pyfiglet.figlet_format(text, font=font)
    except pyfiglet.FontNotFound:
        print(Fore.RED + f"  Font '{font}' not found. Try: fonts" + Style.RESET_ALL)
        return
    if rainbow:
        print(colorize_rainbow(art))
    else:
        print(COLORS.get(color, Fore.WHITE) + art + Style.RESET_ALL)
    print(Fore.WHITE + Style.DIM + f"  font: {font}  color: {'rainbow' if rainbow else color}" + Style.RESET_ALL + "\n")

def main():
    print_header()

    current_font = "big"
    current_color = "cyan"
    rainbow = False

    while True:
        try:
            user_input = input(Fore.WHITE + "> " + Style.RESET_ALL).strip()
        except (KeyboardInterrupt, EOFError):
            print(Fore.CYAN + "\nBye!" + Style.RESET_ALL)
            sys.exit(0)

        if not user_input:
            continue

        parts = user_input.split(None, 1)
        cmd = parts[0].lower()

        if cmd in ("quit", "exit", "q"):
            print(Fore.CYAN + "Bye!" + Style.RESET_ALL)
            break

        elif cmd == "fonts":
            print(Fore.YELLOW + "\nAvailable fonts:\n" + Style.RESET_ALL)
            cols = 5
            for i, f in enumerate(FONTS):
                end = "\n" if (i + 1) % cols == 0 else "  "
                print(f"  {f:<16}", end=end)
            print("\n")

        elif cmd == "color":
            if len(parts) < 2:
                print(Fore.YELLOW + f"  Colors: {', '.join(COLORS.keys())}\n" + Style.RESET_ALL)
            elif parts[1].lower() in COLORS:
                current_color = parts[1].lower()
                rainbow = False
                print(Fore.WHITE + f"  Color set to {current_color}\n" + Style.RESET_ALL)
            else:
                print(Fore.RED + f"  Unknown color. Options: {', '.join(COLORS.keys())}\n" + Style.RESET_ALL)

        elif cmd == "font":
            if len(parts) < 2:
                print(Fore.YELLOW + f"  Current font: {current_font}. Type 'fonts' to see all.\n" + Style.RESET_ALL)
            elif parts[1].lower() not in FONTS:
                print(Fore.RED + f"  Unknown font '{parts[1]}'. Type 'fonts' to see options.\n" + Style.RESET_ALL)
            else:
                current_font = parts[1].lower()
                print(Fore.WHITE + f"  Font set to {current_font}\n" + Style.RESET_ALL)

        elif cmd == "rainbow":
            rainbow = not rainbow
            state = "ON" if rainbow else "OFF"
            print(Fore.WHITE + f"  Rainbow mode {state}\n" + Style.RESET_ALL)

        elif cmd == "random":
            current_font = random.choice(FONTS)
            current_color = random.choice(list(COLORS.keys()))
            rainbow = random.random() > 0.7
            print(Fore.WHITE + f"  Randomized: font={current_font}, color={'rainbow' if rainbow else current_color}\n" + Style.RESET_ALL)

        else:
            render(user_input, current_font, current_color, rainbow)

if __name__ == "__main__":
    main()
