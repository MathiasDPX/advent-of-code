from colorama import Fore, init
import importlib.util
import re
import shutil
import timeit
import sys
import os
from datetime import datetime

init()


def clear_caches(module):
    for obj in vars(module).values():
        cache_clear = getattr(obj, "cache_clear", None)
        if callable(cache_clear):
            cache_clear()


def run_solution(year, day):
    day_str = f"{day:02d}"
    solution_path = os.path.join(str(year), day_str, "solution.py")

    if not os.path.exists(solution_path):
        raise FileNotFoundError(f"Solution file not found: {solution_path}")

    original_cwd = os.getcwd()
    solution_dir = os.path.dirname(solution_path)
    os.chdir(solution_dir)

    import_time = 0
    parts = []
    try:
        spec = importlib.util.spec_from_file_location("solution", "solution.py")
        solution_module = importlib.util.module_from_spec(spec)
        sys.modules["solution"] = solution_module

        start_time = timeit.default_timer()
        spec.loader.exec_module(solution_module)
        import_time = timeit.default_timer() - start_time

        # Run part1
        if hasattr(solution_module, "part1"):
            parts.append(run_timed(solution_module.part1, clear=lambda: clear_caches(solution_module)))

        # Run part2
        if hasattr(solution_module, "part2"):
            parts.append(run_timed(solution_module.part2, clear=lambda: clear_caches(solution_module)))

    finally:
        os.chdir(original_cwd)
        sys.modules.pop("solution", None)

    # delete __pycache__ caused by import
    shutil.rmtree(os.path.join(str(year), day_str, "__pycache__"), ignore_errors=True)

    return parts, import_time


def run_timed(func, repeat=3, clear=None):
    # First call is for the answer; the timed runs go through timeit,
    # which disables the GC while measuring. Best of `repeat` wins.
    result = func()
    if clear:
        clear()

    def run():
        if clear:
            clear()
        return func()

    best = min(timeit.repeat(run, repeat=repeat, number=1))
    if clear:
        clear()
    return result, best


def fmt_time(seconds):
    if seconds < 1e-3:
        return f"{seconds * 1e6:5.1f} µs"
    if seconds < 1:
        return f"{seconds * 1e3:5.1f} ms"
    if seconds < 60:
        return f"{seconds:5.2f} s "
    m, s = divmod(seconds, 60)
    return f"{int(m):3d}m {s:02.0f}s"


def color_time(seconds):
    text = fmt_time(seconds)
    if seconds < 0.1:
        # sub 100ms is good
        return f"{Fore.GREEN}{text}{Fore.RESET}"
    if seconds < 1:
        # sub 1s is meh
        return f"{Fore.YELLOW}{text}{Fore.RESET}"
    
    # ayayay
    return f"{Fore.RED}{text}{Fore.RESET}"


TIME_W = 8  # fmt_time() always returns a string this wide

ANSI_ESCAPE = re.compile(r"\x1b\[[0-9;]*m")


def pad(cell, width):
    return " " * max(width - len(ANSI_ESCAPE.sub("", cell)), 0) + cell


def print_header(show_year):
    headers = (["Year"] if show_year else []) + ["Day", "Time P1", "Time P2", "Import", "Total"]
    widths = ([4] if show_year else []) + [3, TIME_W, TIME_W, TIME_W, TIME_W]
    print("| " + " | ".join(h.rjust(w) for h, w in zip(headers, widths)) + " |")
    print("|" + "|".join("-" * (w + 2) for w in widths) + "|")
    return widths


def print_row(cells, widths):
    print("| " + " | ".join(pad(c, w) for c, w in zip(cells, widths)) + " |", flush=True)


def resolve_values(value, min_value=None, max_value=None):
    value = str(value).strip().lower()
    if value == "*" or value == "all":
        if min_value is None or max_value is None:
            raise ValueError("'*' requires min_value and max_value")
        return list(range(min_value, max_value + 1))

    result = set()

    for part in value.split(","):
        part = part.strip()
        if "-" in part:
            start, end = map(int, part.split("-"))
            if start > end:
                start, end = end, start
            result.update(range(start, end + 1))
        else:
            result.add(int(part))

    return sorted(result)


def solution_row(year, day, show_year):
    if not os.path.exists(os.path.join(str(year), f"{day:02d}")):
        return None

    try:
        parts, import_time = run_solution(year, day)
    except Exception as e:
        print(f"[{year}/{day:02d}] {Fore.RED}{e}{Fore.RESET}")
        return None

    total = sum(t for _, t in parts) + import_time

    row = []
    if show_year:
        row.append(str(year))
    row.append(f"{day:02d}")
    for i in (0, 1):
        if i < len(parts):
            row.append(color_time(parts[i][1]))
        else:
            row.append("-")
    row += [color_time(import_time), color_time(total)]

    return row


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python run_solution.py <years> <days>")
        print("  e.g. python run_solution.py 2026 1-4")
        print("       python run_solution.py all all")
        sys.exit(1)

    years_arg, days_arg = sys.argv[1:3]

    # resolve years and days into lists
    years = resolve_values(years_arg, min_value=2015, max_value=datetime.now().year)
    days = resolve_values(days_arg, min_value=1, max_value=25)

    show_year = len(years) > 1
    targets = [
        (year, day)
        for year in years
        for day in days
        if os.path.exists(os.path.join(str(year), f"{day:02d}"))
    ]

    if not targets:
        print("Nothing to run.")
    else:
        print("")
        widths = print_header(show_year)
        for year, day in targets:
            row = solution_row(year, day, show_year)
            if row is None:
                continue
            print_row(row, widths)
        print("")
