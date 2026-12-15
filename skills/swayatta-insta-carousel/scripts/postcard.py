"""HTML building blocks for the पोस्टकार्ड (postcard) theme.

Import it from the script that writes the slides:

    import sys; sys.path.insert(0, "<skill folder>/scripts")
    from postcard import PAPER, INK, RED, BLUE, MUTED, frame, stamp, postmark, letter

Every function returns an HTML string with inline styles, ready for a .dc.html slide.
No third-party packages are needed.
"""

PAPER, INK, RED, BLUE, MUTED = "#E2ECF3", "#14212B", "#C42B1C", "#17479E", "#48555F"
RULE, SHADOW = "#A9BAC6", "#B4C5D1"


def frame(content, gap=30):
    """Whole 1080x1350 slide: airmail stripes around a pale blue sheet."""
    stripes = (f"repeating-linear-gradient(135deg,{RED} 0 44px,#FFFFFF 44px 88px,"
               f"{BLUE} 88px 132px,#FFFFFF 132px 176px)")
    return (
        f'<div style="position:relative;overflow:hidden;width:1080px;height:1350px;'
        f'background:{stripes};color:{INK};font-family:Mukta,sans-serif">'
        f'<div style="position:absolute;inset:34px;background:{PAPER}"></div>'
        f'<div style="position:absolute;inset:34px;box-sizing:border-box;padding:44px 52px;'
        f'display:flex;flex-direction:column;gap:{gap}px">{content}</div></div>'
    )


def _edge(length, count, dx, dy, r=8):
    gap = (length / count - 2 * r) / 2
    step = f"l{dx * gap:.2f} {dy * gap:.2f}"
    return (step + f"a{r} {r} 0 0 0 {dx * 2 * r} {dy * 2 * r}" + step) * count


def stamp(picture, w, h, left, right, rot=0, pad=24, font=34):
    """Perforated stamp. `picture` is HTML or SVG of exactly w x h px."""
    W, H = w + 2 * pad, h + 2 * pad + int(font * 1.5)
    nx, ny = round(W / 28), round(H / 28)
    d = ("M0 0" + _edge(W, nx, 1, 0) + _edge(H, ny, 0, 1)
         + _edge(W, nx, -1, 0) + _edge(H, ny, 0, -1) + "Z")
    return (
        f'<div style="position:relative;width:{W}px;height:{H}px;flex:none;transform:rotate({rot}deg)">'
        f'<svg aria-hidden="true" width="{W}" height="{H}" viewBox="0 0 {W} {H}" '
        f'style="position:absolute;left:0;top:0;overflow:visible">'
        f'<path d="{d}" transform="translate(7 8)" fill="{SHADOW}"/><path d="{d}" fill="#FFFFFF"/></svg>'
        f'<div style="position:absolute;left:{pad}px;top:{pad}px">{picture}</div>'
        f'<div style="position:absolute;left:{pad}px;right:{pad}px;bottom:{int(pad * .55)}px;'
        f'display:flex;justify-content:space-between;font-family:Khand,sans-serif;font-weight:700;'
        f'font-size:{font}px;line-height:1.3;color:{INK}"><span>{left}</span><span>{right}</span></div></div>'
    )


def blank_stamp(w=300, h=150):
    """Picture for an empty stamp: a dashed box with a question mark."""
    return (
        f'<div style="width:{w}px;height:{h}px;box-sizing:border-box;border:4px dashed {RED};display:flex;'
        f'align-items:center;justify-content:center;font-family:Khand,sans-serif;font-weight:700;'
        f'font-size:{int(h * .86)}px;line-height:1;color:{RED}">?</div>'
    )


def postmark(line1, line2, position, size=200, color=INK):
    """Cancellation mark. `position` is CSS, e.g. "right:150px;bottom:-62px"."""
    waves = "".join(f'<path d="M205 {70 + k * 22}q22 -14 44 0t44 0t44 0t44 0"/>' for k in range(5))
    return (
        f'<svg aria-hidden="true" width="{int(size * 1.85)}" height="{size}" viewBox="0 0 390 210" '
        f'style="position:absolute;{position};opacity:.72"><g fill="none" stroke="{color}" stroke-width="5">'
        f'<circle cx="105" cy="105" r="96"/><circle cx="105" cy="105" r="68" stroke-width="3"/>{waves}</g>'
        f'<text x="105" y="100" text-anchor="middle" font-family="Khand" font-weight="700" font-size="36" '
        f'fill="{color}">{line1}</text><text x="105" y="134" text-anchor="middle" font-family="Mukta" '
        f'font-weight="800" font-size="26" fill="{color}">{line2}</text></svg>'
    )


def letter(text, signature, size=50, color=BLUE):
    """Handwritten note (Kalam) on ruled lines, signed at the right."""
    lh = int(size * 1.5)
    return (
        f'<div style="font-family:Kalam,Mukta,cursive;font-size:{size}px;line-height:{lh}px;color:{color};'
        f'background-image:linear-gradient(transparent {lh - 3}px,{RULE} {lh - 3}px);'
        f'background-size:100% {lh}px">{text}'
        f'<div style="text-align:right;font-weight:700">{signature}</div></div>'
    )
