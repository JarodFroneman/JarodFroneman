#!/usr/bin/env python3
"""Generate the matched GitHub profile hero SVGs."""

from __future__ import annotations

from html import escape
from pathlib import Path
import re


ROOT = Path(__file__).resolve().parent

PORTRAIT_TONES = [
    ".....................eeeefffffeddcdddeefffffffffeef.....................",
    "...................eeeffd977664222333323468acefffffeef..................",
    "................eeeffc951011110000001111000012359bdffeee................",
    "...............eefea52001221011000000122111100100138dffee...............",
    ".............eefea411122012101110100101111101011002128efec9.............",
    "............efe9321121121102101111001101020001100002002afc94............",
    "..........eee92013211111221221002211332222111233431010008d9400..........",
    ".........eef6023322334455655555445555666766566677764200006a4000.........",
    "........eef802333345778a99aaaaaaaaaaaaaabaaaaaaa9998742000650000........",
    ".......eef91122347aabbbbbcccddddddddccccbbbbaaaaa9999862000300000.......",
    ".......eef4111237bcccccddccccccccccccbbbbbbbbaaaa99999873000000000......",
    "......eeee3012258dddddeddccccccccccbbcbbbbbbbaaaa99988876310000000......",
    ".....deef8012247accdddddddcccccbbbbbbbbbbabaaaa99999888875200000000.....",
    ".....deee3233469cddddcddddcccccccbbbbbbbbaaaaaa99999887885210000000.....",
    "....bdefa244557accddddcccddcccccbbbbbbbbbbbbaaa999999887752210000002....",
    "....bdee9455558cccdddddddddccccbbbbabbbbbbbbaaa999999887753211000002....",
    "...9bdeea45446bddcddddddddddcccbbbbabbbbbbbaaaaaaaaa99877752110000028...",
    "...9bdeec55458ccdcdddca9999aaa9aaaa999aaaa999888777788877762110000028...",
    "...9bdeee64558cccccb9866544433445678899876543222344555666663110001028...",
    "...9bdcab74559cccbaa8766543222234578aa9753210012344555556664126510028c..",
    "..79bdc7aba859ccccba86677434543467accba853212543334324566764267510128c..",
    "..79bdd98cbc79bcdddcccba987776678abcdca855567877666557788774366501128c..",
    "..79bdeb9b8989bccdcccddcaaa9889abccccca866678888888888988874468501138b..",
    "..79bdeca97988bbcdddccbbaaaaabbccccccba976678999999999998764488301128b..",
    "...9bdedb97ba6abbddddcccbbbbbbaabcccdcb987678aaaaa9999888663696111138b..",
    "...9bddecbba979abccddddddccbaa99bccddcb9876679bbbaa998877654673011138...",
    "...9bddddccc97aabbccdddcccba8898acbbcba8766678aaaa9988776654651112238...",
    "...9bdddddcb969abbbcccccba998999997699763246779a999887765543511112238...",
    "....bdddddddc779abbbbbbba999aaaa988876555446789a999887666543111112238...",
    "....bcdddddde86889aabbaaaaaaa988775654565434556788887766532310111213....",
    "....bdeeeeede85687899aaaaaa87666665467764344434567787664432310011112....",
    ".....66555555446778889aaa976544432233333322345555677655433221111111.....",
    "......111111113567888889986668999998877787778986556655443222222222......",
    "......332223333456688889976789abba99877788888975345554432233222333......",
    ".333333322223444446788887566789aa9876556788898753344443322333223333333..",
    "333322232111333135567777655567899877766667788654322334335422333333333333",
    "3332122210013325ba76676655556778788766777776565442113334ac95233334333333",
    "33211111001234afdaba86545456666766664345666554443222345569cda53444433334",
    "3221100000026dfc7aaba85443454455544332345554333323344556348bed8443333344",
    "22100123579aefd959baaa97644333323221122333332233444566657559cdea55433334",
    "3568bdefffffffc877baaabaa97655433333233333344445556666654768cdefedccbb99",
    "dfffffeddeeffecb73abbbbbbbaa99877665555555555555567766653588cefffeeeeefe",
    "eeeedeeefffffecd917abbbbaabaaaa988876666665555567777765534aaefffffeeeeee",
    "dedeeffffffffedeb237abbbba97654333323334676666788777665537ddfffffffefffe",
    "deeffffffffffeeed71679bba64433333221111115888998888776546effffffffffefed",
    "efffffffffffffffdc52679a5444433222212111018aaa9999887655cfffffffffffeddd",
    "ffffffffffffffffdbc647864444333222211111105aaaaa9998776afffffffffffffecd",
    "efffffffffedcdffecdd65854443333222211111104baaaa9998889fffffdbaaaabdffdd",
]

ROLES = [
    "Full Stack Developer",
    "COO Caberg Asset Management",
    "AI Systems and Agentic Engineer",
    "Corporate Operations Manager",
    "Licensed Financial Service Provider",
]

META = [
    ("Location", "Port Elizabeth, South Africa"),
    ("Education", "BIT Software Development, NMU"),
    ("Current Focus", "Hedge Fund COO, Developer"),
    ("Portfolio", "cabergasset.com"),
    ("Email", "jarodfroneman@gmail.com"),
]

SKILLS = [
    ("React", 70),
    ("Next.js", 84),
    ("Node.js", 86),
    ("TypeScript", 104),
    ("Tailwind", 88),
    ("Python", 78),
    ("Docker", 78),
    ("Postgres", 92),
    ("AWS", 65),
    ("Git", 58),
    ("Figma", 72),
    ("C++", 62),
    ("MQL", 64),
    ("Pine Script", 108),
    ("AI Employee Agents", 168),
    ("AI Engineering", 136),
    ("SQL", 62),
]

PALETTES = {
    "dark": {
        "bg0": "#030712",
        "bg1": "#07111F",
        "bg2": "#0B1020",
        "panel0": "#111A2D",
        "panel1": "#0A1020",
        "header0": "#141D31",
        "header1": "#0B1222",
        "pill0": "#132038",
        "pill1": "#0C172A",
        "text": "#F8FAFC",
        "text_soft": "#DCE7F7",
        "muted": "#94A3B8",
        "faint": "#64748B",
        "border": "#FFFFFF",
        "shadow": "#000000",
        "accent1": "#7C3AED",
        "accent2": "#22D3EE",
        "accent3": "#10B981",
        "ascii1": "#22D3EE",
        "ascii2": "#A78BFA",
        "ascii3": "#7C3AED",
        "noise": "#FFFFFF",
        "panel_opacity": "0.82",
        "border_opacity": "0.11",
        "shadow_opacity": "0.62",
        "noise_opacity": "0.045",
        "reflection_opacity": "0.10",
    },
    "light": {
        "bg0": "#FFFFFF",
        "bg1": "#F5F9FF",
        "bg2": "#ECF5FF",
        "panel0": "#FFFFFF",
        "panel1": "#F8FAFC",
        "header0": "#FFFFFF",
        "header1": "#F1F5F9",
        "pill0": "#F8FBFF",
        "pill1": "#EEF6FF",
        "text": "#0F172A",
        "text_soft": "#1E293B",
        "muted": "#475569",
        "faint": "#64748B",
        "border": "#0F172A",
        "shadow": "#0F172A",
        "accent1": "#2563EB",
        "accent2": "#06B6D4",
        "accent3": "#10B981",
        "ascii1": "#2563EB",
        "ascii2": "#06B6D4",
        "ascii3": "#0EA5E9",
        "noise": "#0F172A",
        "panel_opacity": "0.88",
        "border_opacity": "0.10",
        "shadow_opacity": "0.15",
        "noise_opacity": "0.022",
        "reflection_opacity": "0.22",
    },
}


def fmt(value: float) -> str:
    return f"{value:.4f}".rstrip("0").rstrip(".")


def tone_row_markup(row: str) -> str:
    runs: list[str] = []
    current: tuple[str, str] | None = None
    chars: list[str] = []

    def flush() -> None:
        if not chars or current is None:
            return
        fill, opacity = current
        content = "".join(chars)
        if fill:
            runs.append(f'<tspan fill="{fill}" fill-opacity="{opacity}">{content}</tspan>')
        else:
            runs.append(content)

    for token in row:
        if token == ".":
            key = ("", "")
            char = " "
        else:
            level = int(token, 16)
            luminance = level / 15
            if level < 8:
                opacity = min(0.96, 0.26 + (0.5 - luminance) / 0.5 * 0.70)
                key = ("url(#asciiShadowGradient)", f"{opacity:.2f}")
                char = "#"
            else:
                opacity = min(0.96, 0.26 + (luminance - 0.5) / 0.5 * 0.70)
                key = ("url(#asciiHighlightGradient)", f"{opacity:.2f}")
                char = "@"
        if key != current:
            flush()
            chars = []
            current = key
        chars.append(char)
    flush()
    return "".join(runs)


def ascii_mask(index: int, line: str) -> str:
    cycle = 15.0
    start = 0.35 + index * 0.075
    span = 0.28
    width = 310.0
    chars = max(1, len(line.rstrip()))
    times = [0.0, start / cycle]
    values = [0.0, 0.0]
    for step in range(1, chars + 1):
        times.append((start + span * step / chars) / cycle)
        values.append(width * step / chars)
    times.extend([0.90, 0.94, 1.0])
    values.extend([width, width, 0.0])
    y = 96 + index * 8.1
    return f'''    <mask id="asciiLine{index}" maskUnits="userSpaceOnUse" x="72" y="{fmt(y - 7)}" width="320" height="10">
      <rect x="76" y="{fmt(y - 7)}" width="0" height="10" fill="#FFFFFF">
        <animate attributeName="width" values="{';'.join(fmt(v) for v in values)}" keyTimes="{';'.join(fmt(t) for t in times)}" calcMode="discrete" dur="15s" repeatCount="indefinite"/>
      </rect>
    </mask>'''


def role_mask(index: int, phrase: str) -> tuple[str, str, str]:
    cycle = 25.0
    slot_start = index * 5.0
    slot_end = (index + 1) * 5.0
    type_span = min(2.7, 0.09 * len(phrase) + 0.45)
    width = len(phrase) * 11.15

    times = [0.0]
    values = [0.0]
    if slot_start > 0:
        times.append(slot_start / cycle)
        values.append(0.0)
    for step in range(1, len(phrase) + 1):
        times.append((slot_start + type_span * step / len(phrase)) / cycle)
        values.append(width * step / len(phrase))
    times.append((slot_end - 0.40) / cycle)
    values.append(width)
    times.append(slot_end / cycle)
    values.append(0.0)
    if slot_end < cycle:
        times.append(1.0)
        values.append(0.0)

    if index == 0:
        opacity_times = [0.0, (slot_end - 0.42) / cycle, slot_end / cycle, 1.0]
        opacity_values = [1, 1, 0, 0]
    elif index == len(ROLES) - 1:
        opacity_times = [0.0, slot_start / cycle, (slot_start + 0.02) / cycle, (slot_end - 0.42) / cycle, 1.0]
        opacity_values = [0, 0, 1, 1, 0]
    else:
        opacity_times = [0.0, slot_start / cycle, (slot_start + 0.02) / cycle, (slot_end - 0.42) / cycle, slot_end / cycle, 1.0]
        opacity_values = [0, 0, 1, 1, 0, 0]

    mask = f'''    <mask id="roleMask{index}" maskUnits="userSpaceOnUse" x="526" y="183" width="590" height="28">
      <rect x="526" y="183" width="0" height="28" fill="#FFFFFF">
        <animate attributeName="width" values="{';'.join(fmt(v) for v in values)}" keyTimes="{';'.join(fmt(t) for t in times)}" calcMode="discrete" dur="25s" repeatCount="indefinite"/>
      </rect>
    </mask>'''
    cursor_x = ";".join(fmt(526 + value) for value in values)
    opacity = ";".join(str(value) for value in opacity_values)
    opacity_keys = ";".join(fmt(value) for value in opacity_times)
    cursor = f'''      <g opacity="0">
        <animate attributeName="opacity" values="{opacity}" keyTimes="{opacity_keys}" dur="25s" repeatCount="indefinite"/>
        <rect x="526" y="187" width="2.5" height="20" rx="1.25" fill="url(#accentGradient)" filter="url(#cursorGlow)">
          <animate attributeName="x" values="{cursor_x}" keyTimes="{';'.join(fmt(t) for t in times)}" calcMode="discrete" dur="25s" repeatCount="indefinite"/>
          <animate attributeName="opacity" values="1;1;0;0;1" keyTimes="0;0.46;0.5;0.96;1" dur="0.86s" repeatCount="indefinite"/>
        </rect>
      </g>'''
    return mask, cursor, fmt(width)


def pill(label: str, width: int, x: int, y: int, index: int) -> str:
    slug = re.sub(r"[^a-z0-9]+", "", label.lower())
    reveal = 3.25 + index * 0.11
    pulse = 2.8 + (index % 4) * 0.37
    return f'''      <g transform="translate({x} {y})">
        <g opacity="0">
          <animate attributeName="opacity" from="0" to="1" dur="0.42s" begin="{fmt(reveal)}s" fill="freeze"/>
          <animateTransform attributeName="transform" type="translate" from="0 7" to="0 0" dur="0.42s" begin="{fmt(reveal)}s" fill="freeze"/>
          <rect id="pill-{slug}" x="0" y="0" width="{width}" height="30" rx="8" fill="url(#pillGradient)" stroke="url(#pillStroke)" stroke-width="1" stroke-opacity="0.52" filter="url(#pillGlow)">
            <animate attributeName="stroke-opacity" values="0.42;0.78;0.42" dur="{fmt(pulse)}s" repeatCount="indefinite"/>
            <animate attributeName="x" from="0" to="-2" dur="0.16s" begin="mouseover" fill="freeze"/>
            <animate attributeName="x" from="-2" to="0" dur="0.16s" begin="mouseout" fill="freeze"/>
            <animate attributeName="y" from="0" to="-1" dur="0.16s" begin="mouseover" fill="freeze"/>
            <animate attributeName="y" from="-1" to="0" dur="0.16s" begin="mouseout" fill="freeze"/>
            <animate attributeName="width" from="{width}" to="{width + 4}" dur="0.16s" begin="mouseover" fill="freeze"/>
            <animate attributeName="width" from="{width + 4}" to="{width}" dur="0.16s" begin="mouseout" fill="freeze"/>
            <animate attributeName="height" from="30" to="32" dur="0.16s" begin="mouseover" fill="freeze"/>
            <animate attributeName="height" from="32" to="30" dur="0.16s" begin="mouseout" fill="freeze"/>
          </rect>
          <circle cx="15" cy="15" r="3" fill="url(#accentGradient)" filter="url(#dotGlow)">
            <animate attributeName="r" values="2.5;3.6;2.5" dur="{fmt(pulse)}s" repeatCount="indefinite"/>
          </circle>
          <text x="26" y="19.5" fill="url(#skillTextGradient)" font-family="ui-sans-serif, -apple-system, BlinkMacSystemFont, Segoe UI, sans-serif" font-size="12.5" font-weight="650">{escape(label)}</text>
        </g>
      </g>'''


def social_icon(kind: str, label: str, href: str, x: int, delay: float) -> str:
    if kind == "github":
        icon = '''<path d="M12 2.4a9.6 9.6 0 0 0-3.04 18.7c.48.09.66-.2.66-.46v-1.69c-2.68.58-3.25-1.14-3.25-1.14-.44-1.12-1.08-1.42-1.08-1.42-.88-.6.07-.59.07-.59.97.07 1.49 1 1.49 1 .87 1.49 2.29 1.06 2.85.81.09-.63.34-1.06.62-1.3-2.14-.24-4.39-1.07-4.39-4.76 0-1.05.38-1.91 1-2.58-.1-.24-.43-1.22.09-2.54 0 0 .82-.26 2.64.98A9.2 9.2 0 0 1 12 7.08a9.2 9.2 0 0 1 2.4.32c1.83-1.24 2.64-.98 2.64-.98.52 1.32.19 2.3.09 2.54.63.67 1 1.53 1 2.58 0 3.7-2.26 4.51-4.41 4.75.35.3.65.88.65 1.78v2.57c0 .26.18.56.67.46A9.6 9.6 0 0 0 12 2.4Z" fill="none" stroke="url(#iconGradient)" stroke-width="1.45" stroke-linecap="round" stroke-linejoin="round"/>'''
    elif kind == "linkedin":
        icon = '''<rect x="3" y="3" width="18" height="18" rx="3" fill="none" stroke="url(#iconGradient)" stroke-width="1.5"/><path d="M7.5 10v7M7.5 7.1v.1M11.5 17v-4.1c0-1.7 1-2.9 2.5-2.9s2.5 1.1 2.5 2.9V17M11.5 10v7" fill="none" stroke="url(#iconGradient)" stroke-width="1.6" stroke-linecap="round"/>'''
    elif kind == "x":
        icon = '''<path d="m5 4 14 16M19 4 5 20" fill="none" stroke="url(#iconGradient)" stroke-width="1.7" stroke-linecap="round"/>'''
    else:
        icon = '''<circle cx="12" cy="12" r="9" fill="none" stroke="url(#iconGradient)" stroke-width="1.5"/><path d="M3 12h18M12 3c2.4 2.5 3.6 5.5 3.6 9s-1.2 6.5-3.6 9c-2.4-2.5-3.6-5.5-3.6-9S9.6 5.5 12 3Z" fill="none" stroke="url(#iconGradient)" stroke-width="1.3"/>'''
    return f'''      <a href="{escape(href)}" target="_blank" rel="noopener noreferrer" aria-label="{escape(label)}" cursor="pointer">
      <g transform="translate({x} 519)" opacity="0">
        <animate attributeName="opacity" from="0" to="1" dur="0.45s" begin="{fmt(delay)}s" fill="freeze"/>
        <g filter="url(#iconGlow)">
          <circle cx="14" cy="14" r="14" fill="url(#iconTile)" stroke="url(#pillStroke)" stroke-width="1" stroke-opacity="0.46">
            <animate attributeName="stroke-opacity" values="0.35;0.82;0.35" dur="3.4s" begin="{fmt(delay)}s" repeatCount="indefinite"/>
          </circle>
          <g transform="translate(2 2)">{icon}</g>
        </g>
        <text x="38" y="18" fill="url(#skillTextGradient)" font-family="ui-sans-serif, -apple-system, BlinkMacSystemFont, Segoe UI, sans-serif" font-size="12.5" font-weight="600">{escape(label)}</text>
      </g>
      </a>'''


def make_svg(theme: str) -> str:
    p = PALETTES[theme]
    ascii_masks = "\n".join(ascii_mask(i, line) for i, line in enumerate(PORTRAIT_TONES))
    role_parts = [role_mask(i, phrase) for i, phrase in enumerate(ROLES)]
    role_masks = "\n".join(part[0] for part in role_parts)

    particles = []
    particle_data = [
        (94, 82, 1.5, 8.7, "M0 0 C42 -24 74 36 118 8"),
        (188, 558, 1.2, 10.8, "M0 0 C-30 -64 58 -72 24 -132"),
        (340, 92, 1.0, 12.4, "M0 0 C28 44 -46 76 6 128"),
        (430, 520, 1.8, 9.6, "M0 0 C35 -22 62 18 96 -36"),
        (524, 72, 1.2, 11.7, "M0 0 C-36 30 44 66 6 112"),
        (612, 564, 1.5, 13.1, "M0 0 C46 -64 72 -24 118 -86"),
        (715, 84, 1.1, 9.9, "M0 0 C32 28 -42 72 18 104"),
        (812, 540, 1.7, 12.8, "M0 0 C-42 -38 20 -86 -12 -128"),
        (902, 72, 1.3, 10.3, "M0 0 C48 18 12 76 74 102"),
        (1040, 548, 1.2, 14.0, "M0 0 C-36 -52 22 -96 -34 -142"),
        (1110, 128, 1.6, 11.2, "M0 0 C-58 20 -18 72 -82 92"),
        (248, 308, 0.9, 8.9, "M0 0 C20 -34 48 20 76 -22"),
    ]
    for i, (cx, cy, radius, duration, path) in enumerate(particle_data):
        particles.append(f'''    <circle cx="{cx}" cy="{cy}" r="{radius}" fill="url(#particleGradient)" opacity="0.48" filter="url(#dotGlow)">
      <animateMotion path="{path}" dur="{duration}s" begin="-{i * 0.37}s" repeatCount="indefinite"/>
      <animate attributeName="opacity" values="0.18;0.72;0.18" dur="{duration / 2:.2f}s" begin="-{i * 0.19}s" repeatCount="indefinite"/>
    </circle>''')

    ascii_text = []
    for i, line in enumerate(PORTRAIT_TONES):
        y = 96 + i * 8.1
        ascii_text.append(
            f'        <text x="76" y="{fmt(y)}" mask="url(#asciiLine{i})">{tone_row_markup(line)}</text>'
        )

    roles = []
    cursors = []
    for i, phrase in enumerate(ROLES):
        roles.append(
            f'      <text x="526" y="204" mask="url(#roleMask{i})" fill="url(#accentGradient)" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="18.5" font-weight="650">{escape(phrase)}</text>'
        )
        cursors.append(role_parts[i][1])

    meta_rows = []
    for i, (label, value) in enumerate(META):
        y = 246 + i * 25
        begin = 1.42 + i * 0.2
        meta_rows.append(f'''      <g opacity="0">
        <animate attributeName="opacity" from="0" to="1" dur="0.42s" begin="{fmt(begin)}s" fill="freeze"/>
        <animateTransform attributeName="transform" type="translate" from="-9 0" to="0 0" dur="0.42s" begin="{fmt(begin)}s" fill="freeze"/>
        <circle cx="503" cy="{y - 4}" r="2.5" fill="url(#accentGradient)" filter="url(#dotGlow)">
          <animate attributeName="opacity" values="0.45;1;0.45" dur="{3.0 + i * 0.3:.1f}s" repeatCount="indefinite"/>
        </circle>
        <text x="516" y="{y}" fill="{p['faint']}" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="11.5" letter-spacing="0">{escape(label.upper())}</text>
        <text x="652" y="{y}" fill="{p['text_soft']}" font-family="ui-sans-serif, -apple-system, BlinkMacSystemFont, Segoe UI, sans-serif" font-size="13" font-weight="540">{escape(value)}</text>
      </g>''')

    skill_rows: list[list[tuple[str, int, int]]] = []
    current_row: list[tuple[str, int, int]] = []
    current_width = 0
    for index, (label, width) in enumerate(SKILLS):
        required_width = width + (8 if current_row else 0)
        if current_row and current_width + required_width > 600:
            skill_rows.append(current_row)
            current_row = []
            current_width = 0
            required_width = width
        current_row.append((label, width, index))
        current_width += required_width
    if current_row:
        skill_rows.append(current_row)
    if len(skill_rows) > 3:
        raise ValueError("Capability pills exceed the three-row terminal layout")

    pill_markup = []
    for row_index, row in enumerate(skill_rows):
        x = 500
        y = 405 + row_index * 34
        for label, width, index in row:
            pill_markup.append(pill(label, width, x, y, index))
            x += width + 8

    socials = [
        social_icon("github", "GitHub", "https://github.com/JarodFroneman", 500, 4.28),
        social_icon("linkedin", "LinkedIn", "https://www.linkedin.com/in/jayfroneman/", 650, 4.42),
        social_icon("x", "X / Twitter", "https://x.com/jarodfroneman", 808, 4.56),
        social_icon("globe", "Portfolio", "https://cabergasset.com", 958, 4.70),
    ]

    svg = f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" width="1180" height="610" viewBox="0 0 1180 610" preserveAspectRatio="xMidYMid meet" role="img" aria-labelledby="title desc">
  <title id="title">Jay Froneman — developer profile hero ({theme} theme)</title>
  <desc id="desc">Animated premium terminal profile banner with an ASCII portrait, skills, professional details, and social links.</desc>
  <defs>
    <clipPath id="outerClip"><rect x="6" y="6" width="1168" height="598" rx="28"/></clipPath>
    <clipPath id="leftClip"><rect x="18" y="28" width="424" height="554" rx="18"/></clipPath>
    <clipPath id="terminalClip"><rect x="458" y="28" width="704" height="554" rx="18"/></clipPath>

    <linearGradient id="bgGradient" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="{p['bg0']}"><animate attributeName="stop-color" values="{p['bg0']};{p['bg1']};{p['bg0']}" dur="12s" repeatCount="indefinite"/></stop>
      <stop offset="0.52" stop-color="{p['bg1']}"><animate attributeName="stop-color" values="{p['bg1']};{p['bg2']};{p['bg1']}" dur="15s" repeatCount="indefinite"/></stop>
      <stop offset="1" stop-color="{p['bg2']}"><animate attributeName="stop-color" values="{p['bg2']};{p['bg0']};{p['bg2']}" dur="18s" repeatCount="indefinite"/></stop>
    </linearGradient>
    <linearGradient id="panelGradient" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="{p['panel0']}" stop-opacity="{p['panel_opacity']}"/>
      <stop offset="0.52" stop-color="{p['panel1']}" stop-opacity="0.90"/>
      <stop offset="1" stop-color="{p['panel0']}" stop-opacity="0.72"/>
    </linearGradient>
    <linearGradient id="terminalHeader" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="{p['header0']}" stop-opacity="0.96"/>
      <stop offset="1" stop-color="{p['header1']}" stop-opacity="0.88"/>
    </linearGradient>
    <linearGradient id="accentGradient" x1="0%" y1="0%" x2="100%" y2="0%">
      <animate attributeName="x1" values="-35%;65%;-35%" dur="8s" repeatCount="indefinite"/>
      <animate attributeName="x2" values="65%;165%;65%" dur="8s" repeatCount="indefinite"/>
      <stop offset="0" stop-color="{p['accent1']}"><animate attributeName="stop-color" values="{p['accent1']};{p['accent2']};{p['accent1']}" dur="9s" repeatCount="indefinite"/></stop>
      <stop offset="0.52" stop-color="{p['accent2']}"><animate attributeName="stop-color" values="{p['accent2']};{p['accent3']};{p['accent2']}" dur="10s" repeatCount="indefinite"/></stop>
      <stop offset="1" stop-color="{p['accent3']}"><animate attributeName="stop-color" values="{p['accent3']};{p['accent1']};{p['accent3']}" dur="11s" repeatCount="indefinite"/></stop>
    </linearGradient>
    <linearGradient id="asciiGradient" x1="0%" y1="0%" x2="100%" y2="100%">
      <animate attributeName="x1" values="0%;100%;0%" dur="7.5s" repeatCount="indefinite"/>
      <animate attributeName="x2" values="100%;0%;100%" dur="7.5s" repeatCount="indefinite"/>
      <stop offset="0" stop-color="{p['ascii1']}"><animate attributeName="stop-color" values="{p['ascii1']};{p['ascii2']};{p['ascii1']}" dur="7s" repeatCount="indefinite"/></stop>
      <stop offset="0.52" stop-color="{p['ascii2']}"><animate attributeName="stop-color" values="{p['ascii2']};{p['ascii3']};{p['ascii2']}" dur="8.5s" repeatCount="indefinite"/></stop>
      <stop offset="1" stop-color="{p['ascii3']}"><animate attributeName="stop-color" values="{p['ascii3']};{p['ascii1']};{p['ascii3']}" dur="10s" repeatCount="indefinite"/></stop>
    </linearGradient>
    <linearGradient id="asciiShadowGradient" x1="0%" y1="0%" x2="100%" y2="100%">
      <animate attributeName="x1" values="0%;85%;0%" dur="8.5s" repeatCount="indefinite"/>
      <animate attributeName="x2" values="100%;15%;100%" dur="8.5s" repeatCount="indefinite"/>
      <stop offset="0" stop-color="{p['accent1']}"><animate attributeName="stop-color" values="{p['accent1']};{p['ascii2']};{p['accent1']}" dur="8s" repeatCount="indefinite"/></stop>
      <stop offset="1" stop-color="{p['ascii2']}"><animate attributeName="stop-color" values="{p['ascii2']};{p['accent1']};{p['ascii2']}" dur="10s" repeatCount="indefinite"/></stop>
    </linearGradient>
    <linearGradient id="asciiHighlightGradient" x1="0%" y1="100%" x2="100%" y2="0%">
      <animate attributeName="x1" values="0%;100%;0%" dur="7.5s" repeatCount="indefinite"/>
      <animate attributeName="x2" values="100%;0%;100%" dur="7.5s" repeatCount="indefinite"/>
      <stop offset="0" stop-color="{p['accent2']}"><animate attributeName="stop-color" values="{p['accent2']};{p['accent3']};{p['accent2']}" dur="7s" repeatCount="indefinite"/></stop>
      <stop offset="1" stop-color="{p['accent3']}"><animate attributeName="stop-color" values="{p['accent3']};{p['accent2']};{p['accent3']}" dur="9s" repeatCount="indefinite"/></stop>
    </linearGradient>
    <linearGradient id="borderShimmer" x1="-100%" y1="0%" x2="0%" y2="100%">
      <animate attributeName="x1" values="-100%;100%;-100%" dur="7s" repeatCount="indefinite"/>
      <animate attributeName="x2" values="0%;200%;0%" dur="7s" repeatCount="indefinite"/>
      <stop offset="0" stop-color="{p['border']}" stop-opacity="0.03"/>
      <stop offset="0.43" stop-color="{p['accent1']}" stop-opacity="0.42"/>
      <stop offset="0.55" stop-color="{p['accent2']}" stop-opacity="0.88"/>
      <stop offset="0.67" stop-color="{p['accent3']}" stop-opacity="0.38"/>
      <stop offset="1" stop-color="{p['border']}" stop-opacity="0.03"/>
    </linearGradient>
    <linearGradient id="pillGradient" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="{p['pill0']}" stop-opacity="0.92"/>
      <stop offset="1" stop-color="{p['pill1']}" stop-opacity="0.86"/>
    </linearGradient>
    <linearGradient id="pillStroke" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="{p['accent1']}" stop-opacity="0.68"/>
      <stop offset="0.5" stop-color="{p['accent2']}" stop-opacity="0.82"/>
      <stop offset="1" stop-color="{p['accent3']}" stop-opacity="0.58"/>
    </linearGradient>
    <linearGradient id="skillTextGradient" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="{p['text']}"/>
      <stop offset="1" stop-color="{p['text_soft']}"/>
    </linearGradient>
    <linearGradient id="iconGradient" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="{p['accent2']}"/>
      <stop offset="0.55" stop-color="{p['accent1']}"/>
      <stop offset="1" stop-color="{p['accent3']}"/>
    </linearGradient>
    <linearGradient id="iconTile" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="{p['pill0']}" stop-opacity="0.94"/>
      <stop offset="1" stop-color="{p['pill1']}" stop-opacity="0.72"/>
    </linearGradient>
    <linearGradient id="scanGradient" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="{p['accent2']}" stop-opacity="0"/>
      <stop offset="0.5" stop-color="{p['accent2']}" stop-opacity="0.28"/>
      <stop offset="1" stop-color="{p['accent1']}" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="reflectionGradient" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="{p['border']}" stop-opacity="0.34"/>
      <stop offset="0.48" stop-color="{p['border']}" stop-opacity="0.05"/>
      <stop offset="1" stop-color="{p['border']}" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="particleGradient" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="{p['accent2']}"/>
      <stop offset="1" stop-color="{p['accent1']}"/>
    </linearGradient>
    <radialGradient id="purpleGlow"><stop offset="0" stop-color="{p['accent1']}" stop-opacity="0.28"/><stop offset="1" stop-color="{p['accent1']}" stop-opacity="0"/></radialGradient>
    <radialGradient id="cyanGlow"><stop offset="0" stop-color="{p['accent2']}" stop-opacity="0.20"/><stop offset="1" stop-color="{p['accent2']}" stop-opacity="0"/></radialGradient>
    <radialGradient id="emeraldGlow"><stop offset="0" stop-color="{p['accent3']}" stop-opacity="0.15"/><stop offset="1" stop-color="{p['accent3']}" stop-opacity="0"/></radialGradient>

    <filter id="panelShadow" x="-20%" y="-20%" width="140%" height="150%">
      <feDropShadow dx="0" dy="18" stdDeviation="24" flood-color="{p['shadow']}" flood-opacity="{p['shadow_opacity']}"/>
    </filter>
    <filter id="asciiGlow" x="-30%" y="-20%" width="160%" height="140%">
      <feGaussianBlur stdDeviation="0.8" result="blur"/>
      <feMerge><feMergeNode in="blur"/><feMergeNode in="SourceGraphic"/></feMerge>
    </filter>
    <filter id="cursorGlow" x="-300%" y="-60%" width="700%" height="220%">
      <feGaussianBlur stdDeviation="3.2" result="blur"/>
      <feMerge><feMergeNode in="blur"/><feMergeNode in="SourceGraphic"/></feMerge>
    </filter>
    <filter id="dotGlow" x="-300%" y="-300%" width="700%" height="700%">
      <feGaussianBlur stdDeviation="2.4" result="blur"/>
      <feMerge><feMergeNode in="blur"/><feMergeNode in="SourceGraphic"/></feMerge>
    </filter>
    <filter id="pillGlow" x="-12%" y="-35%" width="124%" height="170%">
      <feDropShadow dx="0" dy="2" stdDeviation="5" flood-color="{p['accent2']}" flood-opacity="0.11"/>
    </filter>
    <filter id="iconGlow" x="-80%" y="-80%" width="260%" height="260%">
      <feDropShadow dx="0" dy="2" stdDeviation="5" flood-color="{p['accent2']}" flood-opacity="0.22"/>
    </filter>
    <filter id="noiseFilter" x="0" y="0" width="100%" height="100%">
      <feTurbulence type="fractalNoise" baseFrequency="0.82" numOctaves="2" seed="13" result="noise"/>
      <feColorMatrix in="noise" type="saturate" values="0" result="mono"/>
      <feComponentTransfer in="mono"><feFuncA type="table" tableValues="0 0.55"/></feComponentTransfer>
    </filter>

{ascii_masks}
{role_masks}
  </defs>

  <g clip-path="url(#outerClip)">
    <rect x="6" y="6" width="1168" height="598" fill="url(#bgGradient)"/>
    <circle cx="168" cy="66" r="300" fill="url(#purpleGlow)">
      <animate attributeName="cx" values="168;310;168" dur="14s" repeatCount="indefinite"/>
      <animate attributeName="cy" values="66;132;66" dur="17s" repeatCount="indefinite"/>
      <animate attributeName="r" values="270;320;270" dur="12s" repeatCount="indefinite"/>
    </circle>
    <circle cx="910" cy="152" r="330" fill="url(#cyanGlow)">
      <animate attributeName="cx" values="910;1020;910" dur="18s" repeatCount="indefinite"/>
      <animate attributeName="cy" values="152;92;152" dur="15s" repeatCount="indefinite"/>
    </circle>
    <circle cx="828" cy="602" r="300" fill="url(#emeraldGlow)">
      <animate attributeName="cx" values="828;700;828" dur="20s" repeatCount="indefinite"/>
      <animate attributeName="r" values="270;330;270" dur="16s" repeatCount="indefinite"/>
    </circle>
{chr(10).join(particles)}
    <rect x="6" y="6" width="1168" height="598" fill="{p['noise']}" opacity="{p['noise_opacity']}" filter="url(#noiseFilter)">
      <animate attributeName="opacity" values="{p['noise_opacity']};0.018;{p['noise_opacity']}" dur="6s" repeatCount="indefinite"/>
    </rect>
    <rect x="6" y="-80" width="1168" height="72" fill="url(#scanGradient)" opacity="0.12">
      <animate attributeName="y" values="-80;640" dur="10s" repeatCount="indefinite"/>
    </rect>

    <rect x="18" y="28" width="424" height="554" rx="18" fill="url(#panelGradient)" stroke="{p['border']}" stroke-opacity="{p['border_opacity']}" filter="url(#panelShadow)"/>
    <rect x="458" y="28" width="704" height="554" rx="18" fill="url(#panelGradient)" stroke="{p['border']}" stroke-opacity="{p['border_opacity']}" filter="url(#panelShadow)"/>

    <g clip-path="url(#leftClip)">
      <path d="M18 28h424v92C330 78 178 83 18 186Z" fill="url(#reflectionGradient)" opacity="{p['reflection_opacity']}">
        <animate attributeName="opacity" values="{p['reflection_opacity']};0.04;{p['reflection_opacity']}" dur="9s" repeatCount="indefinite"/>
      </path>
      <text x="44" y="58" fill="{p['muted']}" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="10.5" letter-spacing="0">JAROD // PORTRAIT.SVG</text>
      <circle cx="408" cy="54" r="4" fill="{p['accent3']}" filter="url(#dotGlow)">
        <animate attributeName="opacity" values="0.4;1;0.4" dur="1.8s" repeatCount="indefinite"/>
        <animate attributeName="r" values="3.2;4.2;3.2" dur="1.8s" repeatCount="indefinite"/>
      </circle>
      <line x1="44" y1="72" x2="416" y2="72" stroke="url(#borderShimmer)" stroke-width="1" opacity="0.55"/>

      <g filter="url(#asciiGlow)" opacity="0">
        <animate attributeName="opacity" values="0;1;1;0" keyTimes="0;0.04;0.90;1" dur="15s" repeatCount="indefinite"/>
        <animateTransform attributeName="transform" type="translate" values="0 -3;0 4;0 -3" dur="6.8s" repeatCount="indefinite"/>
        <g font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, Liberation Mono, monospace" font-size="6.9" font-weight="500" xml:space="preserve">
{chr(10).join(ascii_text)}
        </g>
      </g>
      <rect x="30" y="76" width="400" height="34" fill="url(#scanGradient)" opacity="0.32" filter="url(#dotGlow)">
        <animate attributeName="y" values="76;500;76" dur="6.4s" repeatCount="indefinite"/>
        <animate attributeName="opacity" values="0.08;0.32;0.08" dur="3.2s" repeatCount="indefinite"/>
      </rect>
      <g opacity="0">
        <animate attributeName="opacity" values="0;0;1;1;0" keyTimes="0;0.31;0.34;0.88;1" dur="15s" repeatCount="indefinite"/>
        <rect x="382" y="501" width="7" height="11" rx="1" fill="url(#accentGradient)" filter="url(#cursorGlow)">
          <animate attributeName="opacity" values="1;1;0;0;1" keyTimes="0;0.46;0.5;0.96;1" dur="0.82s" repeatCount="indefinite"/>
        </rect>
      </g>

      <line x1="44" y1="530" x2="416" y2="530" stroke="url(#borderShimmer)" stroke-width="1" opacity="0.45"/>
      <text x="44" y="552" fill="{p['faint']}" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="10.5" letter-spacing="0">BUILDING SYSTEMS THAT SHIP</text>
      <text x="416" y="552" text-anchor="end" fill="url(#accentGradient)" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="10.5" font-weight="700">ONLINE</text>
    </g>

    <g clip-path="url(#terminalClip)">
      <rect x="458" y="28" width="704" height="50" fill="url(#terminalHeader)"/>
      <circle cx="482" cy="53" r="5.5" fill="#FF5F57"><animate attributeName="opacity" values="0.72;1;0.72" dur="4.4s" repeatCount="indefinite"/></circle>
      <circle cx="500" cy="53" r="5.5" fill="#FEBC2E"><animate attributeName="opacity" values="0.72;1;0.72" dur="4.8s" begin="-1s" repeatCount="indefinite"/></circle>
      <circle cx="518" cy="53" r="5.5" fill="#28C840"><animate attributeName="opacity" values="0.72;1;0.72" dur="5.2s" begin="-2s" repeatCount="indefinite"/></circle>
      <text x="810" y="57" text-anchor="middle" fill="{p['muted']}" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="11.5">jay@github — profile</text>
      <circle cx="1126" cy="53" r="3" fill="{p['accent3']}" filter="url(#dotGlow)"><animate attributeName="opacity" values="0.35;1;0.35" dur="1.7s" repeatCount="indefinite"/></circle>
      <path d="M458 78h704" stroke="url(#borderShimmer)" stroke-width="1" opacity="0.62"/>
      <path d="M458 28h704v102C975 77 681 92 458 180Z" fill="url(#reflectionGradient)" opacity="{p['reflection_opacity']}">
        <animate attributeName="opacity" values="{p['reflection_opacity']};0.035;{p['reflection_opacity']}" dur="11s" begin="-3s" repeatCount="indefinite"/>
      </path>

      <g opacity="0">
        <animate attributeName="opacity" from="0" to="1" dur="0.45s" begin="0.24s" fill="freeze"/>
        <animateTransform attributeName="transform" type="translate" from="0 7" to="0 0" dur="0.45s" begin="0.24s" fill="freeze"/>
        <text x="500" y="107" fill="{p['faint']}" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="10.5">PROFILE / AVAILABLE TO BUILD</text>
        <circle cx="1118" cy="103" r="3.5" fill="{p['accent3']}" filter="url(#dotGlow)"><animate attributeName="r" values="2.8;4;2.8" dur="2.1s" repeatCount="indefinite"/></circle>
      </g>
      <text x="500" y="137" fill="{p['muted']}" font-family="ui-sans-serif, -apple-system, BlinkMacSystemFont, Segoe UI, sans-serif" font-size="16" opacity="0">Hi 👋<animate attributeName="opacity" from="0" to="1" dur="0.45s" begin="0.52s" fill="freeze"/></text>
      <text x="500" y="174" fill="url(#skillTextGradient)" font-family="ui-sans-serif, -apple-system, BlinkMacSystemFont, Segoe UI, sans-serif" font-size="33" font-weight="760" letter-spacing="0" opacity="0">I'm Jay Froneman<animate attributeName="opacity" from="0" to="1" dur="0.52s" begin="0.78s" fill="freeze"/></text>
      <text x="500" y="204" fill="{p['faint']}" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="18.5" font-weight="700">›</text>
{chr(10).join(roles)}
{chr(10).join(cursors)}

      <line x1="500" y1="220" x2="1122" y2="220" stroke="{p['border']}" stroke-opacity="{p['border_opacity']}"/>
{chr(10).join(meta_rows)}

      <line x1="500" y1="376" x2="1122" y2="376" stroke="{p['border']}" stroke-opacity="{p['border_opacity']}"/>
      <g opacity="0">
        <animate attributeName="opacity" from="0" to="1" dur="0.42s" begin="2.55s" fill="freeze"/>
        <text x="500" y="395" fill="{p['faint']}" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="10.5">STACK / CAPABILITIES</text>
        <text x="1122" y="395" text-anchor="end" fill="{p['faint']}" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="10">{len(SKILLS)} MODULES</text>
      </g>
{chr(10).join(pill_markup)}

      <line x1="500" y1="511" x2="1122" y2="511" stroke="{p['border']}" stroke-opacity="{p['border_opacity']}"/>
{chr(10).join(socials)}
    </g>
  </g>

  <rect x="6.6" y="6.6" width="1166.8" height="596.8" rx="27.4" fill="none" stroke="url(#borderShimmer)" stroke-width="1.3"/>
</svg>
'''
    return svg


def main() -> None:
    for theme in ("dark", "light"):
        (ROOT / f"{theme}.svg").write_text(make_svg(theme), encoding="utf-8")


if __name__ == "__main__":
    main()
