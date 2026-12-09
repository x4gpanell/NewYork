"""Presentation-only VLESS Gateway theme. No network or proxy behavior changes."""

import re

_COLOR_REPLACEMENTS = (
    ("59,130,246", "20,184,166"),
    ("96,148,246", "45,212,191"),
    ("59,124,246", "20,184,166"),
    ("37,99,235", "15,118,110"),
    ("46,99,214", "15,118,110"),
    ("#3B82F6", "#14B8A6"),
    ("#3B7CF6", "#14B8A6"),
    ("#60A5FA", "#5EEAD4"),
    ("#6EA3FF", "#5EEAD4"),
    ("#2563EB", "#0F766E"),
    ("#2E63D6", "#0F766E"),
    ("#1D4ED8", "#115E59"),
    ("#1E4CB8", "#115E59"),
    ("#2952C8", "#115E59"),
    ("#2F8FFF", "#2DD4BF"),
    ("#060f1d", "#07131A"),
    ("#0d1b2e", "#10232D"),
    ("#0e1e35", "#15303A"),
    ("#060a14", "#07131A"),
    ("#0a1020", "#0D1E26"),
    ("#0d1428", "#132A34"),
    ("#0c1326", "#10232D"),
    ("#0a1628", "#0D1E26"),
    ("rgba(10,22,40,0.9)", "rgba(13,29,37,0.92)"),
    ("#E8F4FF", "#E9FBF7"),
    ("#3D6B8E", "#5D8E88"),
    ("#7BAED4", "#9ACFC5"),
    ("#F0F4FA", "#F0F8F6"),
    ("#E4EDF9", "#E4F3EF"),
    ("#D5E3F5", "#D1E9E2"),
    ("#F0F3FA", "#F0F8F6"),
    ("#E5ECF8", "#E2F1EC"),
    ("#D9E3F4", "#D0E6DE"),
    ("#EFF4FF", "#E9FBF7"),
    ("#8AA0C4", "#9ACFC5"),
    ("#0F172A", "#102A29"),
    ("#334155", "#3F625E"),
    ("#64748B", "#58716D"),
    ("#48577A", "#4F706B"),
    ("#8694B0", "#58716D"),
    ("#9DC3E8", "#97CFC4"),
)

_VISIBLE_BRANDING = (
    ("<title>ورود · Gateway</title>", "<title>ورود · MMD BLUE · VLESS VPN/Proxy</title>"),
    ("<title>Gateway</title>", "<title>MMD BLUE · VLESS VPN/Proxy</title>"),
    ("<title>Gateway Sub</title>", "<title>MMD BLUE · VLESS Subscription</title>"),
    ('alt="Gateway"', 'alt="MMD BLUE · VLESS VPN/Proxy"'),
    ('class="brand-name">Gateway</div>', 'class="brand-name">MMD BLUE</div>'),
    ('class="mob-title">Gateway</span>', 'class="mob-title">MMD BLUE</span>'),
    ('class="logo-name">Gateway</div>', 'class="logo-name">MMD BLUE</div>'),
    ('class="brand-sub">v11</div>', 'class="brand-sub">VLESS VPN / Proxy</div>'),
    ('class="logo-sub">v11</div>', 'class="logo-sub">VLESS VPN / Proxy</div>'),
)


def apply_branding(html: str) -> str:
    """Apply a readable, high-contrast teal theme and explicit VLESS branding."""
    for old, new in _COLOR_REPLACEMENTS:
        html = html.replace(old, new)
    for old, new in _VISIBLE_BRANDING:
        html = html.replace(old, new)
    html = re.sub(r"(?<!MMD BLUE · )Gateway v11", "MMD BLUE · VLESS/Proxy", html)
    return html
