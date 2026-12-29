#!/usr/bin/env python3
"""Build cleaned jyutau chapter files from the verse source and Clementi OCR."""

from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "raw" / "jyutau-source.tex"
CLEMENTI = ROOT / "clementi.txt"
CHAPTERS = ROOT / "chapters"
RAW_OUT = ROOT / "raw" / "clementi"

RUBY_RE = re.compile(r"\\ruby\{([^{}]*)\}\{([^{}]*)\}")
CJK_RE = re.compile(r"[\u3400-\u9fff\uF900-\uFAFF]")

CHUT = r"\jc{􋈶̕}"
M4 = r"\jc{􍍔̈}"

SIMPLIFIED = {
    "莱": "萊",
    "唤": "喚",
    "爱": "愛",
    "债": "債",
    "丢": "丟",
    "抛": "拋",
    "鹊": "鵲",
    "会": "會",
    "髺": "髻",
}

# Clementi I–XCVII. parts are numbered suffixes or named movements.
CATALOG = [
    (1, "解心事", ["解心事一", "解心事二"], ["一", "二"]),
    (2, "揀心", [], []),
    (3, "唔好死", [], []),
    (4, "聽春鶯", [], []),
    (5, "思想起", [], []),
    (6, "緣慳", [], []),
    (7, "花花世界", [], []),
    (8, "離筵", [], []),
    (9, "訢恨", [], []),
    (10, "辯癡", [], []),
    (11, "嗟怨薄命", ["嗟怨薄命凡五"], ["一", "二", "三", "四", "五"]),
    (12, "真正攞命", ["真正攞命凡六"], ["一", "二", "三", "四", "五", "六"]),
    (13, "花本一樣", ["花本一樣凡二"], ["一", "二"]),
    (14, "薄命多情", [], []),
    (15, "難忍淚", [], []),
    (16, "瀟湘雁", [], []),
    (17, "同心草", [], []),
    (18, "花貌好", [], []),
    (19, "心點忿", [], []),
    (20, "累世", [], []),
    (21, "花本快活", [], []),
    (22, "春果有恨", [], []),
    (23, "多情月", [], []),
    (24, "無情月", [], []),
    (25, "心", [], []),
    (26, "天邊月", [], []),
    (27, "樓頭月", [], []),
    (28, "孤飛雁", [], []),
    (29, "傳書雁", [], []),
    (30, "多情雁", [], []),
    (31, "烟花地", ["烟花地一", "烟花地二", "煙花地一", "煙花地二"], ["一", "二"]),
    (32, "楊花", [], []),
    (33, "鏡花", [], []),
    (34, "花有淚", [], []),
    (35, "容乜易", ["容乜易凡六", "容也易", "容也易凡六"], ["一", "二", "三", "四", "五", "六"]),
    (36, "水噲退", [], []),
    (37, "花易落", [], []),
    (38, "蝴蝶夢", [], []),
    (39, "月難圓", [], []),
    (40, "想前因", [], []),
    (41, "自悔", [], []),
    (42, "義女情男", [], []),
    (43, "唔好熱", [], []),
    (44, "留客", [], []),
    (45, "心把定", [], []),
    (46, "奴等你", [], []),
    (47, "弔秋喜", [], []),
    (48, "傷春", [], []),
    (49, "花心蝶", [], []),
    (50, "燈蛾", [], []),
    (51, "長發夢", [], []),
    (52, "唔好發夢", [], []),
    (53, "相思索", [], []),
    (54, "相思樹", [], []),
    (55, "相思結", [], []),
    (56, "分別淚", ["分別淚凡三", "分別淚一", "分別淚二", "分別淚三"], ["一", "二", "三"]),
    (57, "無情語", [], []),
    (58, "無情眼", [], []),
    (59, "無情曲", [], []),
    (60, "三生債", [], []),
    (61, "桄榔樹", [], []),
    (62, "無了賴", [], []),
    (63, "對垂楊", [], []),
    (64, "聽哀鴻", [], []),
    (65, "我生得咁俏", [], []),
    (66, "唔係乜靚", [], []),
    (67, "乜得咁瘦", [], []),
    (68, "心肝", [], []),
    (69, "真正惡做", [], []),
    (70, "辛苦半世", [], []),
    (71, "人實首惡做", [], []),
    (72, "無可奈", [], []),
    (73, "寄遠", [], []),
    (74, "春花秋月", [], ["春", "花", "秋", "月"]),
    (75, "情一個字", [], []),
    (76, "多情柳", ["多情柳凡二", "多情柳一", "多情柳二"], ["一", "二"]),
    (77, "愁到冇解", [], []),
    (78, "愁到極地", ["愁到極地", "愁到極哋"], []),
    (79, "點算好", ["點算好凡二", "點算好一", "點算好二"], ["一", "二"]),
    (80, "身只一箇", ["身只一個"], []),
    (81, "唔怕命蹇", [], []),
    (82, "嗟怨命少", [], []),
    (83, "吹不斷", [], []),
    (84, "相思纜", [], []),
    (85, "相思病", [], []),
    (86, "銷魂柳", [], []),
    (87, "煙花地", [], []),
    (88, "鴛鴦", [], []),
    (89, "齊紈扇", ["手拈一把齊紈扇"], []),
    (90, "結絲蘿", ["清水燈心煲白果"], []),
    (91, "對孤燈", [], []),
    (92, "桃花扇", [], []),
    (93, "船頭浪", [], []),
    (94, "聽烏啼", [], []),
    (95, "梳髻", ["梳髺"], []),
    (96, "還花債", [], []),
    (97, "點清油", [], []),
]

RUNNING_HEAD = re.compile(
    r"^(?:"
    r"CANTONESE LOVE-SONGS|"
    r"CLEMENTI\b.*|"
    r"INTRODUCTION\b.*|"
    r"\[INTRODUCTION|"
    r"TRANS\w*\b.*|"
    r"TRANSEATION\b.*|"
    r"TRANSUATION\b.*|"
    r"IRANSUCATION\b.*|"
    r"NOTES\b.*|"
    r"NOSES|"
    r".*PREACES.*|"
    r".*PREEACES.*|"
    r"ADs PV AGE\.?|"
    r"BHOURTHSLRERPACE|"
    r"BIGHT ERERAGE:?|"
    r"NINTH PREPACE:?|"
    r"TENTH PREEA CE,?|"
    r"ELEVENTH PREBACE\.?|"
    r"\d+\s+CANTONESE LOVE-SONGS|"
    r"CANTONESE LOVE-SONGS\s+\d+"
    r")\s*$",
    re.I,
)

SONG_HEAD_FIXES = {
    1907: (3, None),
    3164: (23, None),
    3377: (28, None),
    3518: (31, 1),
    3821: (35, 3),
    3907: (35, 5),
    4257: (42, None),
    4298: (43, None),
    4614: (48, None),
    4643: (49, None),
    4716: (52, None),
    4757: (51, None),
    4790: (53, None),
    5024: (57, None),
    5057: (58, None),
    5124: (60, None),
    5171: (61, None),
    5251: (63, None),
    5323: (65, None),
    5594: (71, None),
    5671: (73, None),
    5882: (75, None),
    5978: (77, None),
    6013: (78, None),
    6052: (79, 1),
    6086: (79, 2),
    6359: (86, None),
    6550: (91, None),
    6600: (92, None),
    6678: (94, None),
    6707: (95, None),
}

ROMAN_MAP = {
    "I": 1, "II": 2, "III": 3, "IV": 4, "V": 5, "VI": 6, "VII": 7, "VIII": 8,
    "IX": 9, "X": 10, "XI": 11, "XII": 12, "XIII": 13, "XIV": 14, "XV": 15,
    "XVI": 16, "XVII": 17, "XVIII": 18, "XIX": 19, "XX": 20, "XXI": 21,
    "XXII": 22, "XXIII": 23, "XXIV": 24, "XXV": 25, "XXVI": 26, "XXVII": 27,
    "XXVIII": 28, "XXIX": 29, "XXX": 30, "XXXI": 31, "XXXII": 32, "XXXIII": 33,
    "XXXIV": 34, "XXXV": 35, "XXXVI": 36, "XXXVII": 37, "XXXVIII": 38,
    "XXXIX": 39, "XL": 40, "XLI": 41, "XLII": 42, "XLIII": 43, "XLIV": 44,
    "XLV": 45, "XLVI": 46, "XLVII": 47, "XLVIII": 48, "XLIX": 49, "L": 50,
    "LI": 51, "LII": 52, "LIII": 53, "LIV": 54, "LV": 55, "LVI": 56,
    "LVII": 57, "LVIII": 58, "LIX": 59, "LX": 60, "LXI": 61, "LXII": 62,
    "LXIII": 63, "LXIV": 64, "LXV": 65, "LXVI": 66, "LXVII": 67, "LXVIII": 68,
    "LXIX": 69, "LXX": 70, "LXXI": 71, "LXXII": 72, "LXXIII": 73, "LXXIV": 74,
    "LXXV": 75, "LXXVI": 76, "LXXVII": 77, "LXXVIII": 78, "LXXIX": 79,
    "LXXX": 80, "LXXXI": 81, "LXXXII": 82, "LXXXIII": 83, "LXXXIV": 84,
    "LXXXV": 85, "LXXXVI": 86, "LXXXVII": 87, "LXXXVIII": 88, "LXXXIX": 89,
    "XC": 90, "XCI": 91, "XCII": 92, "XCIII": 93, "XCIV": 94, "XCV": 95,
    "XCVI": 96, "XCVII": 97,
}

PREFACE_HEADS = [
    (986, "Author's Preface"),
    (998, "Second Preface"),
    (1056, "The Preface of Shek the Taoist"),
    (1106, "Fourth Preface"),
    (1153, "Fifth Preface"),
    (1180, "Sixth Preface"),
    (1234, "Seventh Preface"),
    (1252, "Eighth Preface"),
    (1303, "Ninth Preface"),
    (1361, "Tenth Preface"),
    (1408, "Eleventh Preface"),
    (1456, "Twelfth Preface"),
]


def ruby_bases(text: str) -> list[str]:
    bases: list[str] = []
    i = 0
    needle = r"\ruby{"
    while True:
        start = text.find(needle, i)
        if start < 0:
            break
        j = start + len(needle)
        depth = 1
        base_chars: list[str] = []
        while j < len(text) and depth:
            ch = text[j]
            if ch == "{":
                depth += 1
            elif ch == "}":
                depth -= 1
                if depth == 0:
                    break
            if depth:
                base_chars.append(ch)
            j += 1
        bases.append("".join(base_chars))
        i = j + 1
    return bases


def skeleton(text: str) -> str:
    bases = ruby_bases(text)
    chars = "".join(bases) if bases else text
    chars = "".join(CJK_RE.findall(chars))
    for src, dst in SIMPLIFIED.items():
        chars = chars.replace(src, dst)
    return chars


NOTE_HEAD_FIXES = {
    "AvuTHor’s PREFACE.": "Author's Preface.",
    "AvuTHor's PREFACE.": "Author's Preface.",
    "Second PREFACE.": "Second Preface.",
    "NOSES": "",
}

INTRO_FIXES = [
    ("the El a by Sung Hokphang 34 fB", "the Yue Ou by Sung Hok-phang"),
    ("Yong Séng Pho #4 # FA", "Yong Séng Pho"),
    ("Yong Séng Pho \\#4 \\# FA", "Yong Séng Pho"),
    ("Au Fung-chhi [fi /Al HE", "Au Fung-chhi"),
    ("where | have", "where I have"),
    ("THE author of the Cantonese Songs", "The author of the Cantonese Songs"),
    ("Chit Tsz-yung, J-¥- Af, a prefect of Tsheng-chau, a Jf", "Chiu Tsz-yung, a prefect of Tsheng-chau"),
    ("Chit Tsz-yung, #{J-¥- Af, a prefect of Tsheng-chau, a Jf", "Chiu Tsz-yung, a prefect of Tsheng-chau"),
    ("Emperor Tô Kwong, wit", "Emperor Tô Kwong"),
    ("Emperor To Kwong, wit", "Emperor Tô Kwong"),
    ("Zswk Wa Khing Tham, 2% 48", "Tsuk Wa Khing Tham"),
    ("Tsuk Wa Khing Tham, 2% 48", "Tsuk Wa Khing Tham"),
    ("Tsuk Wa Khing Tham, 2\\% 48", "Tsuk Wa Khing Tham"),
    ("Zswk Wa Khing Tham", "Tsuk Wa Khing Tham"),
    ("and By the modern Kwangtung", "and the modern Kwangtung"),
    ("By Be ‘", "‘"),
    ("mF title of the reign", "Title of the reign"),
    ("Laotsze oe who", "Laotsze, who"),
    ("known as filet", "known as the Taoist classic"),
    ("Greek 6dds as used", "Greek word for the way as used"),
    ("characters a and have become", "characters have become"),
    ("Colloguial", "Colloquial"),
    ("Pilerim", "Pilgrim"),
    ("prefer'as poetry Songs; IV,-X!1. 3, XLVI, or Seno xr Vileusmin style",
     "prefer as poetry Songs IV, XI. 3, XLVI, or Song XLVII. In style it is"),
    ("prefer’as poetry Songs; IV,-X!1. 3, XLVI, or Seno xr Vileusmin style",
     "prefer as poetry Songs IV, XI. 3, XLVI, or Song XLVII. In style it is"),
    ("love's isolation The poet", "love's isolation. The poet"),
    ("love’s isolation The poet", "love’s isolation. The poet"),
    ("lovesongs", "love-songs"),
    ("lovepoetry", "love-poetry"),
    ("Chronicle of Sundry States (All )", "Chronicle of Sundry States"),
    ("Tshai the modern Shantung", "Tshai, the modern Shantung"),
    ("Flark the crows", "Hark the crows"),
    ("Sh4ntung", "Shantung"),
    ("L6-lung", "Lô-lung"),
    ("xxvill", "xxviii"),
    ("LVIII1", "LVIII"),
    ("stand*at", "stand at"),
]

KEEP_ALLCAPS = {
    "THE", "AND", "FOR", "BUT", "NOT", "ALL", "HIS", "HER", "SHE", "WHO",
    "WAS", "ARE", "HAD", "HAS", "MAY", "CAN", "DID", "ITS", "OUR", "YOU",
    "ANY", "ONE", "TWO", "NOW", "SEE", "YET", "NOR", "OFF", "OUT", "OWN",
    "TOO", "MRS", "II", "III", "IV", "VI", "IX", "XI", "AD", "BC", "NO",
}

NOTE_KEEP_SHORT = {
    "a", "i", "o", "of", "to", "in", "is", "it", "as", "at", "by", "or", "on",
    "an", "be", "we", "he", "if", "so", "no", "do", "my", "me", "up", "us",
    "am", "vs", "viz", "cf", "pt", "no", "mr", "ms", "st", "dr", "ad", "bc",
    "ii", "iii", "iv", "vi", "ix", "xi", "the", "and", "for", "but", "not",
    "all", "his", "her", "she", "who", "was", "are", "had", "has", "may",
    "can", "did", "its", "our", "you", "any", "one", "two", "now", "see",
    "yet", "nor", "off", "out", "own", "too", "ye", "oh", "ah",
}


NOTE_JUNK = {
    "aR", "Aca", "iB", "aie", "eal", "Dey", "Bel", "Hy", "ag", "Fe", "Bh",
    "Pa",
}


def clean_note_para(text: str) -> str:
    text = strip_ocr_debris(text)
    kept: list[str] = []
    for tok in text.split():
        core = tok.strip(".,;:!?‘’“”'\"()/-")
        if not core:
            kept.append(tok)
            continue
        if core in NOTE_JUNK:
            continue
        if re.search(r"[#\\|=+\[\]{}¥&]", tok):
            continue
        if ")" in tok or "(" in tok and not re.search(r"\d", tok):
            if not re.search(r"[A-Za-z]{4,}", tok):
                continue
        if re.fullmatch(r"\d", core):
            continue
        if any(ord(ch) > 127 and ch not in "‘’“”—–éáíóúàèìòùäöüÉôÔ" and not ("\u0370" <= ch <= "\u03ff") for ch in tok):
            continue
        kept.append(tok)
    text = re.sub(r"\s+", " ", " ".join(kept)).strip()
    text = re.sub(r"\s+\d+\.?\s*CANTONESE LOVE-SONGS\s*$", "", text)
    text = re.sub(r"\s+CANTONESE LOVE-SONGS\s*$", "", text)
    return text.strip(" ,;:")


def tidy_english(text: str) -> str:
    text = text.replace("—-", "—").replace("--", "—")
    text = text.replace("T6 Kwong", "Tô Kwong").replace("To Kwong", "Tô Kwong")
    for src, dst in INTRO_FIXES:
        text = text.replace(src, dst)
    text = text.replace("Flark ", "Hark ")
    text = re.sub(r"\bZhe\b", "The", text)
    text = re.sub(r"\s*\d*[°.]?\s*CANTONESE LOVE-SONGS\s*", " ", text)
    text = re.sub(r"\s+([,.;:!?])", r"\1", text)
    text = re.sub(r"([‘“])\s+", r"\1", text)
    text = re.sub(r"\s+([’”])", r"\1", text)
    text = text.replace("'", "’")
    text = re.sub(r"\s+", " ", text)
    return text.strip()


def strip_ocr_debris(text: str) -> str:
    for src, dst in NOTE_HEAD_FIXES.items():
        text = text.replace(src, dst)
    for src, dst in INTRO_FIXES:
        text = text.replace(src, dst)
    kept: list[str] = []
    for tok in text.split():
        if re.search(r"[#\\|=+\[\]{}]", tok):
            continue
        core = tok.strip(".,;:!?‘’“”'\"()/-")
        if re.fullmatch(r"[A-Z]{2,3}", core) and core not in KEEP_ALLCAPS:
            continue
        if re.search(r"[¥]", tok):
            continue
        kept.append(tok)
    text = " ".join(kept)
    text = tidy_english(text)
    return text


def latex_escape(text: str) -> str:
    repl = {
        "\\": r"\textbackslash{}",
        "&": r"\&",
        "%": r"\%",
        "$": r"\$",
        "#": r"\#",
        "_": r"\_",
        "{": r"\{",
        "}": r"\}",
        "~": r"\textasciitilde{}",
        "^": r"\textasciicircum{}",
    }
    return "".join(repl.get(ch, ch) for ch in text)


def clean_chinese_line(line: str) -> str:
    line = re.sub(r"\\ruby\{出\}\{[^}]*\}", lambda _m: r"\ruby{出}{" + CHUT + "}", line)
    line = line.replace(r"\ruby{唔}{𠄡}", r"\ruby{唔}{" + M4 + "}")
    line = line.replace("{𠄡}", "{" + M4 + "}")
    for src, dst in SIMPLIFIED.items():
        line = line.replace("{" + src + "}", "{" + dst + "}")
        line = line.replace(src, dst)
    line = line.replace("¬¬", "")
    line = re.sub(r"q\\jc\{[^}]*\}\?", "？", line)
    line = line.replace("容也易", "容乜易")
    line = re.sub(r"[’']+\s*$", "", line)
    return line.replace("\t", "").rstrip()


def title_keys(title: str, aliases: list[str], parts: list[str]) -> set[str]:
    keys = {title, *aliases}
    if parts and parts[0] in "一二三四五六":
        keys.update(title + p for p in parts)
        keys.update(alias + p for alias in aliases for p in parts)
    return keys


def match_song_start(sk: str, remaining: list[tuple], current_num: int | None) -> tuple | None:
    if not sk:
        return None
    # Prefer the next expected song, then any later unused title.
    ordered = remaining[:]
    for entry in ordered:
        num, title, aliases, parts = entry
        if current_num == 74 and sk in {"春", "花", "秋", "月"}:
            return None
        if sk in title_keys(title, aliases, parts):
            return entry
    return None


def split_parts(body_lines: list[str], title: str, parts: list[str]) -> list[tuple[str, list[str]]]:
    if not parts:
        return [("", body_lines)]
    buckets: list[tuple[str, list[str]]] = []
    current_label = parts[0]
    current: list[str] = []
    part_index = 0

    def part_label(name: str) -> str:
        if title == "春花秋月":
            return name
        return title + name

    for line in body_lines:
        sk = skeleton(line)
        raw = line.strip()
        next_part = None
        if part_index + 1 < len(parts):
            candidate = parts[part_index + 1]
            keys = {candidate, title + candidate}
            if title == "烟花地":
                keys.update({"煙花地" + candidate, "烟花地" + candidate})
            if title == "容乜易":
                keys.update({"容乜易" + candidate, "容也易" + candidate})
            if sk in keys or raw == candidate:
                next_part = candidate
        if next_part:
            if current:
                buckets.append((part_label(current_label), current))
            current_label = next_part
            current = []
            part_index += 1
            continue
        if sk in {title + current_label, current_label, title, *parts}:
            continue
        current.append(line)
    if current:
        buckets.append((part_label(current_label), current))
    if len(buckets) != len(parts):
        return [("", body_lines)]
    return buckets


def parse_chinese_songs(text: str) -> dict[int, dict]:
    lines = text.splitlines()
    start = next(i for i, line in enumerate(lines) if skeleton(line).startswith("解心事"))
    remaining = list(CATALOG)
    found: dict[int, dict] = {}
    current = None
    buf: list[str] = []
    seen: set[int] = set()

    def flush() -> None:
        nonlocal buf, current
        if current is None:
            return
        num, title, aliases, parts = current
        cleaned = [clean_chinese_line(x) for x in buf]
        found[num] = {"title": title, "parts": split_parts(cleaned, title, parts)}
        buf = []

    i = start
    while i < len(lines):
        line = lines[i]
        sk = skeleton(line)
        if sk == "完":
            break
        hit = match_song_start(sk, remaining, current[0] if current else None)
        if hit and hit[0] not in seen:
            flush()
            current = hit
            remaining = [e for e in remaining if e[0] != hit[0]]
            seen.add(hit[0])
            buf = []
            # Keep a first verse line that is longer than the bare title.
            if sk != hit[1]:
                buf.append(line)
            i += 1
            continue
        if hit and hit[0] in seen:
            flush()
            current = None
            i += 1
            while i < len(lines):
                sk2 = skeleton(lines[i])
                nxt = match_song_start(sk2, remaining, None)
                if (nxt and nxt[0] not in seen) or sk2 == "完":
                    break
                i += 1
            continue
        if current is not None:
            buf.append(line)
        i += 1
    flush()
    return found


def normalize_ocr_line(line: str) -> str:
    line = line.replace("\u00a0", " ").strip()
    line = line.replace("souls sorrow", "soul's sorrow")
    line = line.replace("Cle,", "C. C.")
    line = line.replace("Lanp Court", "Land Court")
    line = re.sub(r"\s+", " ", line)
    return line


def is_noise_line(line: str) -> bool:
    if not line:
        return True
    if RUNNING_HEAD.match(line):
        return True
    if re.fullmatch(r"[\dIVXLCM\s.:'-]+", line) and len(line) < 8:
        return True
    letters = sum(ch.isalpha() for ch in line)
    if letters < 3 and not re.search(r"[A-Za-z]{3,}", line):
        return True
    return False


def join_paragraphs(lines: list[str]) -> list[str]:
    paras: list[str] = []
    buf: list[str] = []

    def flush() -> None:
        nonlocal buf
        if buf:
            text = " ".join(buf)
            text = re.sub(r"(\w)-\s+(\w)", r"\1\2", text)
            text = re.sub(r"\s+", " ", text).strip()
            if text:
                text = re.sub(r"[#\\/\[\]{}|=+]{2,}", " ", text)
                text = re.sub(r"\s+", " ", text).strip()
                if text:
                    text = strip_ocr_debris(text)
                if text:
                    paras.append(text)
            buf = []

    for raw in lines:
        line = normalize_ocr_line(raw)
        if is_noise_line(line):
            flush()
            continue
        if re.match(r"^(?:\d+|[*°])\s+(?:See |Translated |Cf\.)", line):
            continue
        buf.append(line)
        if line.endswith((".", "!", "?", ":", ";", "”", '"')) and len(line) > 40:
            flush()
    flush()
    return paras


def parse_roman_token(token: str) -> int | None:
    token = token.upper()
    token = token.replace("IIT", "III").replace("XCY", "XCV").replace("XCL", "XCI")
    token = token.replace("XCIL", "XCII").replace("XXVITI", "XXVIII")
    token = re.sub(r"[^IVXLC]", "", token)
    return ROMAN_MAP.get(token)


def detect_song_head(lineno: int, line: str) -> tuple[int, int | None] | None:
    if lineno in SONG_HEAD_FIXES:
        return SONG_HEAD_FIXES[lineno]
    raw = line.strip()
    if re.search(r"TRANS|CANTONESE|CLEMENTI|PREFACE|CONTENTS", raw, re.I):
        return None
    if not re.match(r"^[\W\d]*SONG", raw, re.I):
        return None
    if len(raw) > 28:
        return None
    m = re.search(r"SONG[^A-Z0-9]*([A-Z0-9xX ]{1,12})(?:\s*\((\d)\))?", raw, re.I)
    if not m:
        return None
    num = parse_roman_token(m.group(1))
    if not num:
        return None
    part = int(m.group(2)) if m.group(2) else None
    return num, part


def parse_clementi(text: str) -> dict:
    lines = text.splitlines()
    intro_lines = lines[91:121] + [""] + lines[134:860]
    intro_lines += lines[871:878] + lines[973:977]

    prefaces = []
    for idx, (start, title) in enumerate(PREFACE_HEADS):
        end = PREFACE_HEADS[idx + 1][0] - 1 if idx + 1 < len(PREFACE_HEADS) else 1471
        prefaces.append((title, join_paragraphs(lines[start:end])))

    songs: dict[tuple[int, int | None], dict] = {}
    current = None
    buf: list[str] = []
    title = ""
    title_open = False

    def flush_song() -> None:
        nonlocal buf, current, title, title_open
        if current is None:
            return
        paras = join_song_lines(buf)
        if paras and not title:
            title = paras[0]
            paras = paras[1:]
        songs[current] = {"title": title, "paras": paras}
        buf = []
        title = ""
        title_open = False

    for i, line in enumerate(lines[1780:6824], start=1781):
        head = detect_song_head(i, line)
        if head:
            flush_song()
            current = head
            continue
        if current is None:
            continue
        stripped = normalize_ocr_line(line)
        if not title and stripped and not is_noise_line(stripped) and "SONG" not in stripped.upper():
            title = stripped.rstrip("!.").strip()
            title_open = not stripped.endswith((".", "!", "?"))
            continue
        if title_open and stripped and not is_noise_line(stripped):
            title = (title + " " + stripped).strip()
            if stripped.endswith((".", "!", "?")):
                title = title.rstrip("!.").strip()
                title_open = False
            continue
        buf.append(line)
    flush_song()

    notes = []
    for para in join_paragraphs(lines[6826:10146]):
        letters = sum(ch.isalpha() for ch in para)
        if letters < 12:
            continue
        para = re.sub(r"[#*=]{2,}", " ", para)
        para = clean_note_para(para)
        para = re.sub(r"\s+", " ", para).strip()
        if para and sum(ch.isalpha() for ch in para) >= 12:
            notes.append(para)
    intro = join_paragraphs(intro_lines)
    merged: list[str] = []
    for para in intro:
        if merged and (
            not merged[-1].endswith((".", "!", "?", ":", "”", '"'))
            or re.search(r"\b[A-Z]\.$", merged[-1])
        ):
            merged[-1] = merged[-1] + " " + para
        else:
            merged.append(para)
    return {
        "intro": merged,
        "prefaces": prefaces,
        "songs": songs,
        "notes": notes,
    }


def emit_verse(lines: list[str]) -> str:
    out = [r"\begin{jyutauverse}"]
    for line in lines:
        stripped = line.strip()
        if not stripped or stripped.startswith("%"):
            out.append("")
            continue
        if stripped in {"一", "二", "三", "四", "五", "六"}:
            continue
        if stripped.startswith(r"\section"):
            continue
        if stripped in {r"\newpage", "，", ",", "、"}:
            continue
        out.append(stripped + r"\par")
    out.append(r"\end{jyutauverse}")
    return "\n".join(out)


VERSE_NUM_RE = re.compile(r"\s+(?:\d{1,2}|[Il][oO0]|IO)\s*$")


def strip_verse_number(text: str) -> str:
    return VERSE_NUM_RE.sub("", text).strip()


def clean_english_verse_line(text: str) -> str:
    text = strip_verse_number(text)
    text = re.sub(r"\s*\d*[°.]?\s*CANTONESE LOVE-SONGS\s*$", "", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text


def verse_line_complete(text: str) -> bool:
    return strip_verse_number(text).endswith((".", "!", "?", ":", ";", ",", "”", '"'))


def merge_english_wraps(lines: list[str]) -> list[str]:
    out: list[str] = []
    for line in lines:
        words = re.findall(r"[A-Za-z]+", line)
        prev_open = bool(out) and not out[-1].endswith((".", "!", "?"))
        if out and (line[:1].islower() or (prev_open and len(words) <= 3)):
            out[-1] = (out[-1] + " " + line).strip()
        else:
            out.append(line)
    return out


def join_song_lines(lines: list[str]) -> list[str]:
    out: list[str] = []
    buf = ""

    def flush() -> None:
        nonlocal buf
        cleaned = clean_english_verse_line(buf)
        if cleaned:
            out.append(cleaned)
        buf = ""

    for raw in lines:
        line = normalize_ocr_line(raw)
        line = re.sub(r"[|]+$", "", line).strip()
        line = re.sub(r"\s+([?!.,;:])", r"\1", line)
        if is_noise_line(line):
            # Keep an unfinished wrap open; a comma-ended Clementi line is complete.
            if buf and verse_line_complete(buf):
                flush()
            continue
        line = strip_verse_number(line)
        if buf and verse_line_complete(buf) and line[:1].isupper():
            flush()
        last_word = buf.split()[-1] if buf.split() else ""
        if (
            buf
            and not verse_line_complete(buf)
            and line[:1].isupper()
            and len(buf) > 28
            and last_word[:1].islower()
        ):
            flush()
        if buf.endswith("-"):
            buf = buf[:-1] + line
        elif buf:
            buf = buf + " " + line
        else:
            buf = line
        buf = strip_verse_number(buf)
        if buf.endswith((".", "!", "?", ":", ";", "”", '"')):
            flush()
    if buf:
        flush()
    return merge_english_wraps([x for x in out if x])


def emit_english(song: dict | None) -> str:
    if not song:
        return "% Clementi translation missing for this song.\n"
    bits = []
    if song.get("title"):
        bits.append(r"\clementititle{" + latex_escape(tidy_english(strip_ocr_debris(song["title"]))) + "}")
    bits.append(r"\begin{clementiverse}")
    for para in song.get("paras", []):
        cleaned = tidy_english(strip_ocr_debris(para))
        if cleaned:
            bits.append(latex_escape(cleaned) + r"\par")
    bits.append(r"\end{clementiverse}")
    return "\n".join(bits)


def verse_lines(lines: list[str]) -> list[str]:
    out: list[str] = []
    for line in lines:
        stripped = line.strip()
        if not stripped or stripped.startswith("%"):
            continue
        if stripped in {"一", "二", "三", "四", "五", "六"}:
            continue
        if re.fullmatch(r"凡[一二三四五六七八九十]+", stripped):
            continue
        if stripped.startswith(r"\section"):
            continue
        if stripped in {r"\newpage", "，", ",", "、"}:
            continue
        out.append(stripped)
    return out


def english_lines(song: dict | None) -> tuple[str, list[str]]:
    if not song:
        return "", []
    title = tidy_english(strip_ocr_debris(song.get("title") or ""))
    paras = []
    for para in song.get("paras", []):
        cleaned = tidy_english(strip_ocr_debris(para))
        if cleaned:
            paras.append(cleaned)
    return title, paras


def chinese_plain(line: str) -> str:
    bases = ruby_bases(line)
    return ("".join(bases) if bases else line).strip()


def chinese_weight(line: str) -> int:
    chars = skeleton(line)
    return max(1, len(chars))


def english_weight(line: str) -> int:
    words = re.findall(r"[A-Za-z]+", line)
    return max(1, len(words))


def ends_sentence(line: str) -> bool:
    text = chinese_plain(line).rstrip(" ，,、")
    return text.endswith(("。", "！", "？", "!", "?"))


def ends_clause(line: str) -> bool:
    text = chinese_plain(line).rstrip()
    return text.endswith(("。", "！", "？", "!", "?", "，", ",", "、", "；", ";"))


# Manual group sizes, used only when automatic pairing is clearly wrong.
# Each value is the number of Cantonese lines that belong with each Clementi line.
PAIR_OVERRIDES: dict[tuple[int, int | None], list[int]] = {
    (74, 2): [3, 1, 1, 1, 1, 2, 2, 2, 1, 2, 1, 2],
    (74, 3): [3, 1, 1, 1, 2, 1, 1, 2, 1, 1, 2, 2, 1, 1],
    (74, 4): [3, 1, 2, 1, 4, 2, 2, 2, 2, 2, 1, 1],
}


def title_translates_opening(title: str) -> bool:
    if not title:
        return False
    if len(title) >= 42:
        return True
    return (":" in title or "," in title) and len(title) >= 32


def pair_cost(
    chinese: list[str],
    start: int,
    end: int,
    english: str,
    zh_total: int,
    en_weight: int,
    en_total: int,
) -> float:
    take = end - start
    if take <= 0:
        return 40.0
    size_pen = {1: 0.0, 2: 0.15, 3: 2.4, 4: 6.0}.get(take, 8.0 + take)
    zh = sum(chinese_weight(line) for line in chinese[start:end])
    expected = zh_total * en_weight / max(1, en_total)
    len_pen = abs(zh - expected) / max(4.0, expected)
    last = chinese[end - 1]
    punct_pen = 0.0 if ends_sentence(last) else (0.45 if ends_clause(last) else 1.3)
    if chinese_weight(last) <= 1 and end < len(chinese):
        punct_pen += 1.6
    if take == 2 and ends_clause(chinese[start]) and ends_sentence(last):
        punct_pen -= 0.35
    return size_pen + 3.2 * len_pen + punct_pen


def pair_song_lines(
    chinese: list[str],
    english: list[str],
    override: list[int] | None = None,
) -> list[tuple[list[str], str]]:
    if not english:
        return [(chinese, "")] if chinese else []
    if not chinese:
        return [([], line) for line in english]

    if override and sum(override) == len(chinese) and len(override) == len(english):
        groups = []
        cursor = 0
        for take, line in zip(override, english):
            groups.append((chinese[cursor:cursor + take], line))
            cursor += take
        return groups

    n = len(chinese)
    m = len(english)
    zh_weights = [chinese_weight(line) for line in chinese]
    en_weights = [english_weight(line) for line in english]
    zh_total = sum(zh_weights)
    en_total = sum(en_weights)
    max_take = max(4, (n + m - 1) // m + 2)

    inf = 10**9
    dp = [[inf] * (n + 1) for _ in range(m + 1)]
    prev = [[-1] * (n + 1) for _ in range(m + 1)]
    dp[0][0] = 0.0

    for k in range(1, m + 1):
        for i in range(n + 1):
            remain_c = n - i
            remain_e = m - k
            if remain_e == 0 and remain_c:
                continue
            for take in range(0, min(max_take, i) + 1):
                j = i - take
                if dp[k - 1][j] >= inf:
                    continue
                if n >= m and take == 0:
                    continue
                if n >= m and remain_c < remain_e:
                    continue
                cost = dp[k - 1][j] + pair_cost(
                    chinese, j, i, english[k - 1], zh_total, en_weights[k - 1], en_total
                )
                if cost < dp[k][i]:
                    dp[k][i] = cost
                    prev[k][i] = j

    if prev[m][n] < 0:
        # Fall back to the plan's coarse rules if the search cannot cover every line.
        groups: list[list[str]] = [[] for _ in english]
        if abs(n - m) <= 1:
            for idx, line in enumerate(chinese):
                groups[min(idx, m - 1)].append(line)
        elif abs(n - 2 * m) <= max(2, m // 4):
            cursor = 0
            for idx in range(m):
                remaining_c = n - cursor
                remaining_e = m - idx
                take = 2 if remaining_c - 2 >= remaining_e - 1 else 1
                if idx == m - 1:
                    take = remaining_c
                groups[idx] = chinese[cursor:cursor + take]
                cursor += take
        else:
            cursor = 0
            consumed = 0
            target = 0
            for idx, en_weight in enumerate(en_weights):
                target += en_weight
                limit = zh_total * target / en_total
                if idx == m - 1:
                    groups[idx] = chinese[cursor:]
                    break
                start = cursor
                while cursor < n - (m - idx - 1):
                    consumed += zh_weights[cursor]
                    cursor += 1
                    if consumed >= limit and (ends_sentence(chinese[cursor - 1]) or consumed >= limit + 4):
                        break
                if cursor == start:
                    consumed += zh_weights[cursor]
                    cursor += 1
                groups[idx] = chinese[start:cursor]
            if cursor < n:
                groups[-1].extend(chinese[cursor:])
        return [(groups[idx], english[idx]) for idx in range(m)]

    cuts = [n]
    i = n
    for k in range(m, 0, -1):
        i = prev[k][i]
        cuts.append(i)
    cuts.reverse()
    return [(chinese[cuts[k]:cuts[k + 1]], english[k]) for k in range(m)]


def emit_paired(body: list[str], song: dict | None, song_key: tuple[int, int | None] | None = None) -> str:
    chinese = verse_lines(body)
    title, english = english_lines(song)
    bits: list[str] = []
    opening: list[str] = []
    if title and title_translates_opening(title) and chinese and english:
        preview = pair_song_lines(chinese, [title] + english)
        opening = preview[0][0]
        chinese = chinese[len(opening):]
    if title and not opening:
        bits.append(r"\clementititle{" + latex_escape(title) + "}")
    bits.append(r"\begin{jyutaupair}")
    if opening and title:
        bits.append(
            r"\jyutaupairrow{" + r" \\ ".join(opening) + "}{" + latex_escape(title) + "}"
        )
    override = PAIR_OVERRIDES.get(song_key) if song_key else None
    for zh_group, eng in pair_song_lines(chinese, english, override):
        left = r" \\ ".join(zh_group)
        right = latex_escape(eng)
        bits.append(r"\jyutaupairrow{" + left + "}{" + right + "}")
    bits.append(r"\end{jyutaupair}")
    return "\n".join(bits)


def ruby_commands(line: str) -> list[str]:
    cmds: list[str] = []
    i = 0
    while True:
        start = line.find(r"\ruby{", i)
        if start < 0:
            break
        j = start + len(r"\ruby{")
        depth = 1
        while j < len(line) and depth:
            if line[j] == "{":
                depth += 1
            elif line[j] == "}":
                depth -= 1
            j += 1
        if j < len(line) and line[j] == "{":
            depth = 1
            j += 1
            while j < len(line) and depth:
                if line[j] == "{":
                    depth += 1
                elif line[j] == "}":
                    depth -= 1
                j += 1
        cmds.append(clean_chinese_line(line[start:j]))
        i = j
    return cmds


def song_ruby_title(title: str, source_text: str, aliases: list[str] | None = None) -> str:
    wanted = [title, *(aliases or [])]
    char_ruby: dict[str, str] = {}
    for line in source_text.splitlines():
        cmds = ruby_commands(line)
        for cmd in cmds:
            base = skeleton(cmd)
            if len(base) == 1 and base not in char_ruby:
                char_ruby[base] = cmd
        sk = skeleton(line)
        if not any(item in sk for item in wanted):
            continue
        bases = [skeleton(cmd) for cmd in cmds]
        joined = "".join(bases)
        idx = joined.find(title)
        if idx >= 0:
            # Map character index back to ruby commands, assuming one CJK base each.
            start = 0
            picked: list[str] = []
            pos = 0
            for cmd, base in zip(cmds, bases):
                next_pos = pos + len(base)
                if next_pos > idx and pos < idx + len(title):
                    picked.append(cmd)
                pos = next_pos
            if skeleton("".join(picked)) == title:
                return "".join(picked)
    if all(ch in char_ruby for ch in title):
        return "".join(char_ruby[ch] for ch in title)
    return title


def write_songs(chinese: dict[int, dict], clementi: dict, source_text: str) -> None:
    songs_dir = CHAPTERS / "songs"
    songs_dir.mkdir(parents=True, exist_ok=True)
    index = [r"\chapter{Songs}", ""]
    missing = []
    for num, title, aliases, parts in CATALOG:
        entry = chinese.get(num)
        if not entry:
            missing.append(f"{num} {title}")
            continue
        ruby_title = song_ruby_title(title, source_text, aliases)
        path = songs_dir / f"{num:02d}.tex"
        chunks = [rf"\jyutausongheading{{{ruby_title}}}", ""]
        part_blocks = entry["parts"]
        if parts and len(part_blocks) == len(parts):
            for idx, (label, body) in enumerate(part_blocks, start=1):
                chunks.append(rf"\jyutaupartheading{{{label}}}")
                eng = clementi["songs"].get((num, idx))
                chunks.append(emit_paired(body, eng, (num, idx)))
                chunks.append("")
        else:
            body: list[str] = []
            for _, part_body in part_blocks:
                body.extend(part_body)
            eng = clementi["songs"].get((num, None))
            if eng is None:
                part_keys = sorted(k for k in clementi["songs"] if k[0] == num)
                if part_keys:
                    # Fall back to the first matching English block if the
                    # catalog has no unnumbered translation.
                    eng = clementi["songs"][part_keys[0]]
                    chunks.append(emit_paired(body, eng, part_keys[0]))
                else:
                    chunks.append(emit_paired(body, None, (num, None)))
            else:
                chunks.append(emit_paired(body, eng, (num, None)))
        path.write_text("\n".join(chunks) + "\n", encoding="utf-8")
        index.append(rf"\input{{chapters/songs/{num:02d}.tex}}")
    (CHAPTERS / "4-songs.tex").write_text("\n".join(index) + "\n", encoding="utf-8")
    if missing:
        print("Missing Chinese songs:", ", ".join(missing))
    print(f"Wrote {len(CATALOG) - len(missing)} / {len(CATALOG)} songs")


def write_front_and_notes(clementi: dict) -> None:
    intro = [r"\chapter{Introduction}", r"\section*{Translator's Note}", r"\begin{clementiprose}", ""]
    for para in clementi["intro"]:
        intro.append(latex_escape(tidy_english(strip_ocr_debris(para))) + r"\par")
        intro.append("")
    intro.append(r"\end{clementiprose}")
    (CHAPTERS / "2-introduction.tex").write_text("\n".join(intro), encoding="utf-8")

    pref = [r"\chapter{Prefaces}", ""]
    for title, paras in clementi["prefaces"]:
        pref.append(rf"\section{{{latex_escape(title)}}}")
        pref.append(r"\begin{clementiprose}")
        for para in paras:
            pref.append(latex_escape(tidy_english(strip_ocr_debris(para))) + r"\par")
            pref.append("")
        pref.append(r"\end{clementiprose}")
    (CHAPTERS / "3-prefaces.tex").write_text("\n".join(pref), encoding="utf-8")

    notes = [r"\chapter{Notes}", r"\begin{clementiprose}", ""]
    for para in clementi["notes"]:
        notes.append(latex_escape(tidy_english(para)) + r"\par")
        notes.append("")
    notes.append(r"\end{clementiprose}")
    (CHAPTERS / "5-notes.tex").write_text("\n".join(notes), encoding="utf-8")

    RAW_OUT.mkdir(parents=True, exist_ok=True)
    (RAW_OUT / "introduction.txt").write_text("\n\n".join(clementi["intro"]), encoding="utf-8")
    (RAW_OUT / "notes.txt").write_text("\n\n".join(clementi["notes"]), encoding="utf-8")


def main() -> None:
    source = SOURCE.read_text(encoding="utf-8")
    chinese = parse_chinese_songs(source)
    print("Chinese songs found:", len(chinese))
    missing = [f"{n} {t}" for n, t, *_ in CATALOG if n not in chinese]
    print("Missing:", missing)
    clementi = parse_clementi(CLEMENTI.read_text(encoding="utf-8"))
    print("Clementi song keys:", len(clementi["songs"]))
    missing_en = []
    for num, title, aliases, parts in CATALOG:
        if parts:
            for idx in range(1, len(parts) + 1):
                if (num, idx) not in clementi["songs"] and (num, None) not in clementi["songs"]:
                    missing_en.append(f"{num}.{idx}")
        elif (num, None) not in clementi["songs"] and not any(k[0] == num for k in clementi["songs"]):
            missing_en.append(str(num))
    print("Missing English:", missing_en)
    print("Intro paras", len(clementi["intro"]), "notes", len(clementi["notes"]))
    write_front_and_notes(clementi)
    write_songs(chinese, clementi, source)


if __name__ == "__main__":
    main()
