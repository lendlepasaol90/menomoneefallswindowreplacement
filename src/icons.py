"""Line icons and glass diagram."""

def _ic(inner):
    return '<svg viewBox="0 0 64 64" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">' + inner + '</svg>'

# line drawings of each window style (elevation view with operation hints)
STYLE_ICONS = {
    "double-hung": _ic('<rect x="14" y="6" width="36" height="52"/><path d="M14 32h36"/><path d="M32 14v10M28 18l4-4 4 4M32 50V40M28 46l4 4 4-4" stroke="#B26B3A"/>'),
    "casement": _ic('<rect x="14" y="6" width="36" height="52"/><path d="M50 6 20 32l30 26" stroke="#B26B3A"/><path d="M18 30v4"/>'),
    "sliding": _ic('<rect x="6" y="14" width="52" height="36"/><path d="M32 14v36"/><path d="M12 32h12M20 28l4 4-4 4M52 32H40M44 28l-4 4 4 4" stroke="#B26B3A"/>'),
    "picture": _ic('<rect x="6" y="12" width="52" height="40"/><rect x="11" y="17" width="42" height="30" stroke="#B26B3A"/>'),
    "bay": _ic('<path d="M6 16l12-6h28l12 6v36l-12 6H18L6 52Z"/><path d="M18 10v48M46 10v48"/><path d="M24 34h16" stroke="#B26B3A"/>'),
    "awning": _ic('<rect x="8" y="16" width="48" height="32"/><path d="M8 16l24 28 24-28" stroke="#B26B3A"/><path d="M30 44h4"/>'),
    "garden": _ic('<path d="M10 22h44v32H10ZM10 22l8-12h28l8 12"/><path d="M10 40h44" /><path d="M24 40v-6m0 0c-3 0-4-2-4-4 3 0 4 2 4 4Zm0 0c3 0 4-2 4-4-3 0-4 2-4 4ZM40 40v-5m0 0c-2 0-3-2-3-3 2 0 3 1 3 3Z" stroke="#B26B3A"/>'),
    "basement": _ic('<path d="M4 14h56"/><rect x="12" y="22" width="40" height="22"/><path d="M32 22v22"/><path d="M8 52c8-4 40-4 48 0" stroke="#B26B3A"/>'),
    "vinyl": _ic('<rect x="10" y="8" width="44" height="48"/><rect x="18" y="16" width="28" height="32"/><path d="M10 8l8 8M54 8l-8 8M10 56l8-8M54 56l-8-8" stroke="#B26B3A"/>'),
    "energy": _ic('<rect x="12" y="8" width="40" height="48"/><path d="M32 8v48M12 32h40"/><circle cx="46" cy="18" r="0" /><path d="M22 16v8M18 20h8M19 17l6 6M25 17l-6 6" stroke="#B26B3A"/>'),
    "double-pane": _ic('<path d="M24 6v52M40 6v52"/><path d="M24 12h16M24 52h16" stroke="#B26B3A"/><path d="M14 58h36"/>'),
    "triple-pane": _ic('<path d="M18 6v52M32 6v52M46 6v52"/><path d="M18 12h28M18 52h28" stroke="#B26B3A"/><path d="M10 58h44"/>'),
    "custom": _ic('<path d="M10 56V26a22 22 0 0 1 44 0v30Z"/><path d="M32 4v52M10 30h44"/><path d="M4 60h56M4 58v4M60 58v4" stroke="#B26B3A"/>'),
    "glass": _ic('<rect x="10" y="8" width="44" height="48"/><path d="M24 8l6 16-8 10 10 8-4 14M30 24l12 4M22 34l-12 4" stroke="#B26B3A"/>'),
    "replace": _ic('<rect x="8" y="8" width="48" height="48"/><path d="M32 8v48M8 32h48"/><rect x="13" y="13" width="14" height="14" stroke="#B26B3A"/>'),
}
POINT_ICONS = {
    "comfort": _ic('<path d="M32 8v48M12 20l40 24M52 20 12 44"/><circle cx="32" cy="32" r="6" stroke="#B26B3A"/>'),
    "operate": _ic('<rect x="12" y="8" width="40" height="48"/><path d="M12 32h40"/><path d="M32 40v10M27 45l5 5 5-5" stroke="#B26B3A"/>'),
    "clean": _ic('<rect x="10" y="10" width="44" height="44"/><path d="M20 26l8-8M22 40l18-18M36 44l8-8" stroke="#B26B3A"/>'),
    "curb": _ic('<path d="M6 30 32 8l26 22M12 26v30h40V26"/><rect x="24" y="34" width="16" height="14" stroke="#B26B3A"/><path d="M32 34v14" stroke="#B26B3A"/>'),
    "measure": _ic('<rect x="6" y="22" width="52" height="20"/><path d="M14 22v8M22 22v5M30 22v8M38 22v5M46 22v8" stroke="#B26B3A"/>'),
    "doc": _ic('<path d="M16 6h24l10 10v42H16Z"/><path d="M40 6v10h10"/><path d="M24 28h18M24 36h18M24 44h10" stroke="#B26B3A"/>'),
    "talk": _ic('<path d="M8 12h48v30H30L18 54V42H8Z"/><path d="M20 24h24M20 32h14" stroke="#B26B3A"/>'),
    "pin": _ic('<path d="M32 58S12 38 12 24a20 20 0 0 1 40 0c0 14-20 34-20 34Z"/><circle cx="32" cy="24" r="7" stroke="#B26B3A"/>'),
    "tool": _ic('<path d="M40 8a12 12 0 0 0-11 17L8 46l10 10 21-21A12 12 0 0 0 56 24l-8 8-8-8 8-8a12 12 0 0 0-8-8Z"/>'),
    "swap": _ic('<rect x="8" y="8" width="48" height="48"/><path d="M32 8v48M8 32h48"/><path d="M40 16l6 6-6 6" stroke="#B26B3A"/>'),
}


def glass_svg(panes):
    """Cross-section diagram of an insulated glass unit."""
    xs = [70, 130] if panes == 2 else [50, 100, 150]
    out = ['<svg viewBox="0 0 200 220" role="img" aria-label="Cross-section of %s glass with %d panes and %d sealed space%s">' % (
        "double-pane" if panes == 2 else "triple-pane", panes, panes - 1, "" if panes == 2 else "s")]
    out.append('<rect x="%d" y="186" width="%d" height="22" fill="#1D3B3A"/>' % (xs[0] - 14, xs[-1] - xs[0] + 36))
    for i in range(len(xs) - 1):
        out.append('<rect x="%d" y="14" width="%d" height="162" fill="#B26B3A" opacity=".13"/>' % (xs[i] + 8, xs[i + 1] - xs[i] - 8))
        out.append('<rect x="%d" y="176" width="%d" height="12" fill="#5E7672"/>' % (xs[i] + 8, xs[i + 1] - xs[i] - 8))
    for x in xs:
        out.append('<rect x="%d" y="14" width="8" height="174" fill="#E3ECEA" stroke="#1D3B3A" stroke-width="1.500"/>' % x)
    out.append('<path d="M%d 30v130" stroke="#B26B3A" stroke-width="1.8" stroke-dasharray="3 5"/>' % (xs[-1] - 3))
    out.append('</svg>')
    return "".join(out)


