import time
import urllib.request
import subprocess
import sys

REPO_RAW_BASE = "https://githubusercontent.com"
FILES = ["BOOTSTRAP6.md", "EMERGENT_LOG3.md"]
OUTPUT_FILE = "SESSION_INIT.md"


def fetch_raw(filename: str) -> str:
    url = f"{REPO_RAW_BASE}/{filename}?nocache={int(time.time())}"
    req = urllib.request.Request(url, headers={"User-Agent": "Commognition-Init/1.0"})
    with urllib.request.urlopen(req, timeout=15) as resp:
        return resp.read().decode("utf-8")


def copy_to_clipboard(text: str) -> bool:
    commands = [
        ["wl-copy"],
        ["xclip", "-selection", "clipboard"],
        ["xsel", "--clipboard", "--input"],
        ["pbcopy"],
        ["clip"],
    ]
    for cmd in commands:
        try:
            proc = subprocess.run(cmd, input=text.encode("utf-8"), check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            if proc.returncode == 0:
                return True
        except (FileNotFoundError, subprocess.CalledProcessError):
            continue
    return False


def main() -> None:
    parts = []
    for fname in FILES:
        try:
            print(f"Sťahujem {fname} z GitHubu...")
            content = fetch_raw(fname).strip()
            parts.append(content)
        except Exception as e:
            print(f"Chyba pri sťahovaní {fname}: {e}", file=sys.stderr)
            sys.exit(1)

    combined = "\n\n---\n\n".join(parts) + "\n"

    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        f.write(combined)

    print(f"Hotovo: uložené do '{OUTPUT_FILE}' ({len(combined.encode('utf-8'))} B).")

    if copy_to_clipboard(combined):
        print("Obsah bol automaticky skopírovaný aj do systémovej schránky (Ctrl+V).")
    else:
        print(f"Schránka nedostupná — nahraj vygenerovaný súbor '{OUTPUT_FILE}' priamo do čistého okna chatu.")


if __name__ == "__main__":
    main()
