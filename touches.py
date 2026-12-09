import sys

ALIAS = {"z": "haut", "s": "bas", "q": "gauche", "d": "droite"}

if sys.platform == "win32":
    import msvcrt

    def _lire_brut():
        t = msvcrt.getch()
        if t in (b"\xe0", b"\x00"):  # touche spéciale (flèches)
            t = msvcrt.getch()
            return {b"H": "haut", b"P": "bas", b"K": "gauche", b"M": "droite"}.get(t, "")
        return t.decode(errors="ignore").lower()
else:
    import termios
    import tty

    def _lire_brut():
        fd = sys.stdin.fileno()
        ancien = termios.tcgetattr(fd)
        try:
            tty.setraw(fd)
            t = sys.stdin.read(1)
            if t == "\x1b":  # flèches : \x1b[A, \x1b[B, \x1b[C, \x1b[D
                t += sys.stdin.read(2)
        finally:
            termios.tcsetattr(fd, termios.TCSADRAIN, ancien)
        flèches = {"\x1b[A": "haut", "\x1b[B": "bas", "\x1b[C": "droite", "\x1b[D": "gauche"}
        return flèches.get(t, t.lower())


def lire_touche():
    """Renvoie 'haut', 'bas', 'gauche', 'droite', 'r', 'x' ou autre."""
    t = _lire_brut()
    if t == "\x03":  # Ctrl+C
        raise KeyboardInterrupt
    return ALIAS.get(t, t)