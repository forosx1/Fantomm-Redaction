import shutil
import time
import json
import os

SETTINGS_FILE = "settings.json"

THEMES = {
    "dark": {
        "name": "Тёмная",
        "reset": "\033[0m",
        "dim": "\033[90m",
        "title": "\033[97m",
        "text": "\033[37m",
        "accent": "\033[96m",
        "highlight": "\033[92m",
        "error": "\033[91m",
        "success": "\033[92m",
        "warning": "\033[93m",
        "bg": "\033[40m"
    },
    "light": {
        "name": "Светлая",
        "reset": "\033[0m",
        "dim": "\033[37m",
        "title": "\033[30m",
        "text": "\033[90m",
        "accent": "\033[34m",
        "highlight": "\033[32m",
        "error": "\033[31m",
        "success": "\033[32m",
        "warning": "\033[33m",
        "bg": "\033[47m"
    },
    "cyberpunk": {
        "name": "Киберпанк",
        "reset": "\033[0m",
        "dim": "\033[38;5;240m",
        "title": "\033[38;5;51m",
        "text": "\033[38;5;46m",
        "accent": "\033[38;5;201m",
        "highlight": "\033[38;5;226m",
        "error": "\033[38;5;196m",
        "success": "\033[38;5;46m",
        "warning": "\033[38;5;214m",
        "bg": "\033[48;5;16m"
    },
    "retro": {
        "name": "Ретро",
        "reset": "\033[0m",
        "dim": "\033[38;5;136m",
        "title": "\033[38;5;229m",
        "text": "\033[38;5;180m",
        "accent": "\033[38;5;210m",
        "highlight": "\033[38;5;228m",
        "error": "\033[38;5;167m",
        "success": "\033[38;5;108m",
        "warning": "\033[38;5;179m",
        "bg": "\033[48;5;52m"
    },
    "space": {
        "name": "Космос",
        "reset": "\033[0m",
        "dim": "\033[38;5;60m",
        "title": "\033[38;5;159m",
        "text": "\033[38;5;117m",
        "accent": "\033[38;5;219m",
        "highlight": "\033[38;5;228m",
        "error": "\033[38;5;203m",
        "success": "\033[38;5;120m",
        "warning": "\033[38;5;222m",
        "bg": "\033[48;5;17m"
    }
}


def load_settings():
    if os.path.exists(SETTINGS_FILE):
        try:
            with open(SETTINGS_FILE, 'r', encoding='utf-8') as f:
                return json.load(f)
        except:
            return {"theme": "dark"}
    return {"theme": "dark"}


def save_settings(settings):
    with open(SETTINGS_FILE, 'w', encoding='utf-8') as f:
        json.dump(settings, f, ensure_ascii=False, indent=2)


def get_theme():
    settings = load_settings()
    theme_name = settings.get("theme", "dark")
    return THEMES.get(theme_name, THEMES["dark"])


def apply_theme(theme_name):
    if theme_name in THEMES:
        settings = load_settings()
        settings["theme"] = theme_name
        save_settings(settings)
        return True
    return False


def get_terminal_width():
    try:
        return shutil.get_terminal_size().columns
    except:
        return 80


def center(text, width=None):
    if width is None:
        width = get_terminal_width()
    text = str(text)
    if len(text) >= width:
        return text[:width - 1]
    padding = (width - len(text)) // 2
    return " " * padding + text


def divider(char="─", width=None):
    if width is None:
        width = get_terminal_width()
    theme = get_theme()
    content_width = min(width - 10, 50)
    line = char * content_width
    print(theme["dim"] + center(line, width) + theme["reset"])


def section(title, width=None):
    if width is None:
        width = get_terminal_width()
    theme = get_theme()
    print()
    print(theme["title"] + center(title.upper(), width) + theme["reset"])
    divider()


def print_menu(title, options, width=None):
    if width is None:
        width = get_terminal_width()
    theme = get_theme()

    print()
    print(theme["title"] + center(title.upper(), width) + theme["reset"])
    divider()

    for key, desc in options:
        item = f"[{key}] {desc}"
        print(theme["text"] + center(item, width) + theme["reset"])

    divider()
    print()


def print_info(lines, width=None):
    if width is None:
        width = get_terminal_width()
    theme = get_theme()
    print()
    for line in lines:
        print(theme["text"] + center(str(line), width) + theme["reset"])
    print()


def show_start_screen():
    width = get_terminal_width()
    theme = get_theme()

    print()
    print()
    print(theme["title"] + center("FANTOM REDACTION", width) + theme["reset"])
    print(theme["text"] + center("Версия 4.1.0", width) + theme["reset"])
    print(theme["accent"] + center("от EC Studio", width) + theme["reset"])
    print()
    divider("═")
    print()

    from save_system import load_saved_games
    games = load_saved_games()
    total = len(games)
    mob = sum(1 for g in games if g.get('platform') == "Мобайл")
    pc = sum(1 for g in games if g.get('platform') == "ПК")
    hyb = sum(1 for g in games if g.get('platform') == "Гибрид")

    stats = f"Игр: {total}    Мобайл: {mob}    ПК: {pc}    Гибрид: {hyb}"
    print(theme["highlight"] + center(stats, width) + theme["reset"])
    print()
    divider("═")

    if total > 0:
        print()
        print(theme["dim"] + center("Последние игры:", width) + theme["reset"])
        for game in games[-3:]:
            print(theme["text"] + center(f"  ◈ {game['name'][:30]}", width) + theme["reset"])

    print()
    print(theme["accent"] + center("Загрузка...", width) + theme["reset"])
    time.sleep(0.8)
    print()


def themes_menu():
    theme = get_theme()

    while True:
        current = theme['name']

        print()
        print(theme["title"] + center("ТЕМЫ ОФОРМЛЕНИЯ", get_terminal_width()) + theme["reset"])
        divider("═")

        theme_display = {
            "dark": ("1", "Тёмная", "🌑"),
            "light": ("2", "Светлая", "☀️"),
            "cyberpunk": ("3", "Киберпанк", "⚡"),
            "retro": ("4", "Ретро", "📺"),
            "space": ("5", "Космос", "🌌")
        }

        for key, (num, name, icon) in theme_display.items():
            marker = " ◀ текущая" if current == name else ""
            line = f"[{num}] {icon} {name}{marker}"
            print(theme["text"] + center(line, get_terminal_width()) + theme["reset"])

        print(theme["dim"] + center("[0] Назад", get_terminal_width()) + theme["reset"])

        divider("═")

        choice = input(center("Выбор: ", get_terminal_width())).strip()

        theme_map = {"1": "dark", "2": "light", "3": "cyberpunk", "4": "retro", "5": "space"}

        if choice in theme_map:
            apply_theme(theme_map[choice])
            theme = get_theme()
            print(theme["success"] + center(f"✓ Применена: {THEMES[theme_map[choice]]['name']}", get_terminal_width()) + theme["reset"])
            input(center("Нажмите Enter...", get_terminal_width()))
        elif choice == "0":
            break