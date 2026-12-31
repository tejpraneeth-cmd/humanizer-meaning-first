#!/usr/bin/env python3
"""Compare protected source/revision literals. Flags are advisory, not semantic proof."""
import argparse
import json
from collections import Counter
from pathlib import Path
import re
import sys

# Common measurement conventions, not a full language, citation or math parser.
NUM = r"[+\-−]?(?:(?:\d{1,3}(?:,\d{3})+|\d+)(?:\.\d+)?|\.\d+)(?:[eE][+\-−]?\d+)?"
BOUND = r"(?<![\w.])"
UNIT = r"(?:m/s²|m/s\^2|m/s|rad/s|rad|km/h|N[·⋅]m|N|kWh|mWh|Wh|kW|mW|µW|μW|W|mAh|Ah|mA|µA|μA|A|mV|µV|μV|V|GHz|MHz|kHz|Hz|RPM|rpm|MPa|kPa|Pa|kg|mg|µg|μg|g|km|cm|mm|µm|μm|nm|m²|cm²|mm²|m³|cm³|mm³|m|ms|µs|μs|ns|s|min|h|°C|°F|K|°|dB|%|percent|percentage points|GB|MB|KB|GiB|MiB|KiB|bytes|bits)"
# Preserve currency symbols/codes with amounts, including Indian digit grouping.
MONEY_NUM = r"[+\-−]?(?:\d{1,3}(?:,\d{3})+|\d{1,3}(?:,\d{2})*,\d{3}|\d+)(?:\.\d+)?"
CURRENCY = r"(?:US\$|CA\$|AU\$|A\$|C\$|HK\$|S\$|[$€£¥₹₩]|\b(?:INR|USD|EUR|GBP|JPY|CAD|AUD|CNY|KRW)\b)"
PATTERNS = {
    "currency amounts": re.compile(BOUND + CURRENCY + r"[ \t]*" + MONEY_NUM + r"(?!\d|,\d)"),
    "number-unit pairs": re.compile(BOUND + NUM + r"[ \t]*" + UNIT + r"(?![\w/²³])"),
    "numeric comparisons": re.compile(r"(?:<=|>=|≤|≥|≠|≈|<|>|=|±)[ \t]*" + NUM),
    "numeric ranges and tolerances": re.compile(BOUND + NUM + r"[ \t]*(?:–|—|-|±|\bto\b)[ \t]*" + NUM),
    "numeric literals": re.compile(BOUND + NUM + r"(?!\d)"),
    "numeric ordinals": re.compile(r"\b\d+(?:st|nd|rd|th)\b", re.I),
    "URLs": re.compile(r"https?://[^\s<>\"'\])]+"),
    "DOIs": re.compile(r"\b10\.\d{4,9}/[^\s<>\"'\])]+"),
    "email addresses": re.compile(r"\b[A-Za-z0-9._%+\-]+@[A-Za-z0-9.\-]+\.[A-Za-z]{2,}\b"),
    "Markdown link targets": re.compile(r"\]\(([^)\n]+)\)"),
    "numeric citations": re.compile(r"\[\s*\d+(?:\s*[,;–—-]\s*\d+)*\s*\]"),
    "parenthetical author-year references": re.compile(r"\([^()\n]*[A-Za-z][^()\n]*?,?\s+(?:18|19|20)\d{2}[a-z]?(?:[;,][^()\n]*)?\)"),
    "narrative author-year references": re.compile(r"\b[A-Z][\w'’\-]+(?:\s+et\s+al\.)?\s*\((?:18|19|20)\d{2}[a-z]?\)"),
    "YAML frontmatter": re.compile(r"(?ms)\A---[ \t]*\n.*?^---[ \t]*$"),
    "fenced code": re.compile(r"(?ms)^[ \t]*(?P<fence>`{3,}|~{3,})[^\n]*\n.*?^[ \t]*(?P=fence)[ \t]*$"),
    "inline code": re.compile(r"(?<!`)`+[^`\n]+`+(?!`)"),
    "plain equation expressions": re.compile(r"(?m)\b[A-Za-z][A-Za-z0-9_]*[ \t]*=[ \t]*[A-Za-z0-9_().+*/ \t-]+(?=[.;\n]|$)"),
    "delimited equations": re.compile(r"\$\$[\s\S]+?\$\$|(?<!\$)\$(?!\$)[^$\n]+?\$(?!\$)|\\\([\s\S]+?\\\)|\\\[[\s\S]+?\\\]"),
    "direct quoted spans": re.compile(r'“[^”\n]+”|"[^"\n]+"|(?<!\w)‘(?:[^’\n]|(?<=\w)’(?=\w))+’(?!\w)|(?<!\w)\'(?:[^\'\n]|(?<=\w)\'(?=\w))+\'(?!\w)'),
    "uppercase acronyms": re.compile(r"\b[A-Z]{2,}(?:[-/][A-Z0-9]{2,})*\b"),
    "alphanumeric identifiers": re.compile(r"\b(?=[A-Za-z0-9_-]*[A-Za-z])(?=[A-Za-z0-9_-]*\d)[A-Za-z][A-Za-z0-9]*(?:[-_][A-Za-z0-9]+)*\b"),
}
NORMALIZE_WS = {"currency amounts", "number-unit pairs", "numeric comparisons", "numeric ranges and tolerances"}
# These lexical cues are advisory: equivalent wording may trigger flags, and unchanged
# cue words can still have different scope or meanings.
LOGIC_PATTERNS = {
    "logic cue: number words": re.compile(r"\b(?:zero|one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|thirteen|fourteen|fifteen|sixteen|seventeen|eighteen|nineteen|twenty|thirty|forty|fifty|sixty|seventy|eighty|ninety|hundred|thousand|million|billion|trillion|half|quarter|twice|double|triple)\b", re.I),
    "logic cue: ordinal and sequence words": re.compile(r"\b(?:first|second|third|fourth|fifth|sixth|seventh|eighth|ninth|tenth|eleventh|twelfth|thirteenth|fourteenth|fifteenth|sixteenth|seventeenth|eighteenth|nineteenth|twentieth|thirtieth|fortieth|fiftieth|sixtieth|seventieth|eightieth|ninetieth|hundredth|thousandth|millionth|initial|final|last|next|preceding|following|former|latter)\b", re.I),
    "logic cue: direction and position": re.compile(r"\b(?:left|right|leftward|rightward|leftmost|rightmost|front|rear|back|forward|forwards|backward|backwards|reverse|clockwise|anticlockwise|counterclockwise|upstream|downstream|inward|outward|upward|downward|upper|lower|top|bottom|north|south|east|west|horizontal|vertical|inner|outer|proximal|distal|anterior|posterior|inside|outside|input|output|primary|secondary)\b", re.I),
    "logic cue: effect direction and comparison": re.compile(r"\b(?:increase[sd]?|increasing|decrease[sd]?|decreasing|reduce[sd]?|reducing|raise[sd]?|raising|higher|lower|greater|smaller|larger|positive|negative|increase|decrease|improve[sd]?|improving|worsen[sd]?|worsening|minimum|maximum|mean|median|peak)\b", re.I),
    "logic cue: explicit qualifiers": re.compile(r"\b(?:automatically|instantly|permanently|guaranteed|always)\b", re.I),
    "logic cue: modality": re.compile(r"\b(?:may|might|could|can|should|must|will|would|likely|unlikely|possibly|potentially|necessarily)\b", re.I),
    "logic cue: negation/exception": re.compile(r"\b(?:not|no|never|none|neither|nor|without|unless|except|cannot)\b|\b\w+n['’]t\b", re.I),
    "logic cue: quantities and scope": re.compile(r"\b(?:all|each|every|any|some|few|several|many|most|only|at least|at most|up to|no more than|more than|less than|fewer than|under|above|within|between)\b", re.I),
    "logic cue: conditions and timing": re.compile(r"\b(?:if|provided that|subject to|when|until|before|after|during|while|once|not yet|already|still)\b", re.I),
}

# Ignore ordinary function words only on unmistakably uppercase heading-like lines.
# Explicit protected terms are still checked, including IS as a domain identifier.
HEADING_FUNCTION_WORDS = frozenset("A AN AND AS AT BE BY FOR FROM IN INTO IS IT OF ON OR THE TO WITH VIA".split())

def heading_function_word(text, match):
    if match.group(0) not in HEADING_FUNCTION_WORDS:
        return False
    start = text.rfind("\n", 0, match.start()) + 1
    end = text.find("\n", match.end())
    line = text[start:end if end != -1 else len(text)]
    return line.isupper() and len(re.findall(r"[A-Z]{2,}", line)) >= 2

def extract(kind, pattern, text):
    values = []
    for match in pattern.finditer(text):
        if kind == "uppercase acronyms" and heading_function_word(text, match):
            continue
        if kind in NORMALIZE_WS:
            values.append(re.sub(r"[ \t]+", "", match.group(0)))
        elif kind in ("URLs", "DOIs"):
            values.append(match.group(0).rstrip(".,;:!?"))
        elif kind.startswith("logic cue:"):
            tok = match.group(0).casefold()

            values.append(tok)
        elif kind == "Markdown link targets":
            values.append(match.group(1))
        else:
            values.append(match.group(0))
    return Counter(values)

def anchor_pattern(anchor):
    return re.compile(
        (r"(?<!\w)" if anchor[0].isalnum() else "") +
        re.escape(anchor) +
        (r"(?!\w)" if anchor[-1].isalnum() else "")
    )

def load_protected_terms(path, explicit, source):
    """Read exact, source-selected phrases; reject unsourced or invalid selections."""
    terms = list(explicit)
    if path is not None:
        saved = json.loads(path.read_text(encoding="utf-8-sig"))
        if not isinstance(saved, list):
            raise ValueError("protect-file must contain a JSON array of strings")
        terms.extend(saved)
    result = []
    for term in terms:
        if not isinstance(term, str) or not term.strip():
            raise ValueError("protected terms must be nonempty strings")
        if not anchor_pattern(term).search(source):
            raise ValueError(f"protected term is absent from the exact source: {term!r}")
        if term not in result:
            result.append(term)
    return result



NEG_EXPANSIONS = {
    "cant": "can not",
    "cannot": "can not",
    "wont": "will not",
    "wouldnt": "would not",
    "couldnt": "could not",
    "shouldnt": "should not",
    "mustnt": "must not",
    "didnt": "did not",
    "doesnt": "does not",
    "dont": "do not",
    "havent": "have not",
    "hasnt": "has not",
    "hadnt": "had not",
    "isnt": "is not",
    "arent": "are not",
    "wasnt": "was not",
    "werent": "were not",
}

def expand_negative_contractions(text):
    def repl(m):
        raw = m.group(0)
        key = re.sub(r"[^a-z]", "", raw.casefold())
        return NEG_EXPANSIONS.get(key, raw)
    return re.sub(r"\b(?:cannot|[A-Za-z]+n[’\']t)\b", repl, text)

def normalize_timing_phrases(text):
    return re.sub(r"\bprior\s+to\b", "before", text, flags=re.I)

def expand_unambiguous_d_for_modality(text):
    # Only expand "'d" when paired with an explicit modal/preference verb; leave ambiguous forms (e.g. "I'd read") untouched.
    return re.sub(
        r"\b(i|we|you|he|she|they)[’\']d\s+(like|prefer|rather|appreciate|suggest|recommend|hope|want)\b",
        r"\1 would \2",
        text,
        flags=re.I,
    )

# Conservative relation heuristic: compare only fully parsed parallel simple clauses.
# Unknown syntax remains a manual semantic review task; never infer equivalence.
CLAUSE = re.compile(r"^(?:the\s+)?(?P<subject>[\w-]+(?:\s+[\w-]+){0,3}?)\s+(?P<verb>[a-z]+s)\s+(?P<object>.+)$", re.I)
def simple_relations(text):
    parts = re.split(r";|\.\s+|,\s*(?:while|whereas|and)\s+", text.strip().rstrip("."), flags=re.I)
    if len(parts) < 2:
        return None
    rows = []
    for part in parts:
        m = CLAUSE.fullmatch(part.strip())
        if not m:
            return None
        subject, verb, obj = (m[k].casefold() for k in ("subject", "verb", "object"))
        if re.search(r"\b(?:and|or|if|not|that|which|when|while)\b", subject + " " + obj):
            return None
        rows.append((subject, verb, normalized(obj)))
    return rows if len({r[0] for r in rows}) == len(rows) else None

# A second conservative parser handles parallel modal, passive and past-tense
# clauses. It only reports reassignment when both sides have the same subject
# and predicate inventories. Unsupported grammar is not evidence of equivalence.
EXTENDED_CLAUSE = re.compile(
    r"^(?:the\s+)?(?P<subject>[\w-]+(?:\s+[\w-]+){0,3}?)\s+"
    r"(?P<verb>(?:may|might|must|can|could|should|will|would)\s+[a-z]+"
    r"|(?:was|were|is|are)\s+[a-z]+ed(?:\s+with)?"
    r"|[a-z]+ed|drove|read|wrote|sent|held|made|took|gave|ran)\b"
    r"(?:\s+(?P<object>.+))?$", re.I
)

def extended_relations(text):
    parts = re.split(r";|\.\s+|,\s*(?:while|whereas|and|but)\s+|\s+and\s+",
                     text.strip().rstrip("."), flags=re.I)
    if len(parts) < 2:
        return None
    rows = []
    for part in parts:
        m = EXTENDED_CLAUSE.fullmatch(part.strip())
        if not m:
            return None
        subject, verb, obj = (normalized((m[k] or "").casefold()) for k in ("subject", "verb", "object"))
        if re.search(r"\b(?:and|or|if|not|that|which|when|while|before|after|but)\b", subject + " " + obj):
            return None
        rows.append((subject, verb, obj))
    return rows if len({row[0] for row in rows}) == len(rows) else None

TEMPORAL_CLAUSE = re.compile(
    r"^(?:the\s+)?(?P<a>[\w-]+(?:\s+[\w-]+){0,3}?\s+[a-z]+s)"
    r"\s+(?P<rel>before|after)\s+"
    r"(?:the\s+)?(?P<b>[\w-]+(?:\s+[\w-]+){0,3}?\s+[a-z]+s)$", re.I
)

def temporal_edge(text):
    m = TEMPORAL_CLAUSE.fullmatch(normalize_timing_phrases(text.strip().rstrip(".")))
    if not m:
        return None
    a, b = (normalized(m[k].casefold()) for k in ("a", "b"))
    if any(re.search(r"\b(?:and|or|if|not|when|while|before|after)\b", event) for event in (a, b)):
        return None
    return (a, b) if m["rel"].casefold() == "before" else (b, a)

def modal_bindings(rows):
    bindings = {}
    for subject, verb, obj in rows:
        parts = verb.split()
        if len(parts) != 2 or parts[0] not in {"may", "might", "must", "can", "could", "should", "will", "would"}:
            return None
        bindings[(subject, parts[1], obj)] = parts[0]
    return bindings

def relation_changes(source, revised):
    issues = []
    a, b = simple_relations(source), simple_relations(revised)
    if not a or not b:
        a, b = extended_relations(source), extended_relations(revised)
    if a and b:
        issues.extend(reassignment(a, b))
        # A modal may move to another action without moving that action.
        # Compare only matching subject/action/object inventories.
        ma, mb = modal_bindings(a), modal_bindings(b)
        if ma and mb and ma.keys() == mb.keys() and ma != mb:
            issues.append(("possible modality reassignment", Counter(map(str, ma.items())) - Counter(map(str, mb.items())),
                           Counter(map(str, mb.items())) - Counter(map(str, ma.items()))))
        # Identical subjects and objects, but reassigned verbs.
        va, vb = {(sub, obj): verb for sub, verb, obj in a}, {(sub, obj): verb for sub, verb, obj in b}
        if va.keys() == vb.keys() and Counter(va.values()) == Counter(vb.values()) and va != vb:
            issues.append(("possible verb reassignment", Counter(map(str, va.items())) - Counter(map(str, vb.items())),
                           Counter(map(str, vb.items())) - Counter(map(str, va.items()))))
    t1, t2 = temporal_edge(source), temporal_edge(revised)
    if t1 and t2 and set(t1) == set(t2) and t1 != t2:
        issues.append(("possible temporal relation reversal", Counter([str(t1)]), Counter([str(t2)])))
    return issues

def reassignment(a, b):
    if not a or not b:
        return []
    # Require identical subject and predicate/object inventories. Only flag reassignment.
    if Counter(x[0] for x in a) != Counter(x[0] for x in b) or Counter(x[1:] for x in a) != Counter(x[1:] for x in b):
        return []
    left, right = Counter(map(str, a)), Counter(map(str, b))
    return [("possible clause relation reassignment", left-right, right-left)] if left != right else []

# Narrow active/passive equivalence for a single, definite inclusion event.
# Keep subject and object intact. Never use a document-wide "not" -> "no" rewrite.
# Other verbs, embedded clauses, quantifiers and uncertain parses remain flagged.
_INCLUSION_NP = r"[A-Za-z][A-Za-z-]*(?: [A-Za-z][A-Za-z-]*){0,3}"
_INCLUSION_ACTIVE = re.compile(
    rf"the (?P<subject>{_INCLUSION_NP}) did not include an? (?P<object>{_INCLUSION_NP})\.",
    re.I,
)
_INCLUSION_PASSIVE = re.compile(
    rf"no (?P<object>{_INCLUSION_NP}) was included in the (?P<subject>{_INCLUSION_NP})\.",
    re.I,
)
_INCLUSION_UNSAFE = re.compile(
    r"\b(?:and|or|nor|not|no|never|none|any|all|each|every|some|only|most|"
    r"many|few|several|if|unless|except|which|who|that|when|while|before|"
    r"after|during|without|until|may|might|could|must|should|will|would|"
    r"first|last|another|other|either|neither|respectively)\b", re.I,
)

def negative_inclusion_binding(text):
    text = normalized(expand_negative_contractions(text))
    m = _INCLUSION_ACTIVE.fullmatch(text) or _INCLUSION_PASSIVE.fullmatch(text)
    if not m:
        return None
    subject, obj = m["subject"], m["object"]
    if _INCLUSION_UNSAFE.search(subject + " " + obj):
        return None
    # Capitalisation is deliberately preserved for names and abbreviations.
    return subject, obj

def equivalent_inclusion_negation(source, revised, left, right):
    if (left, right) not in ((Counter({"not": 1}), Counter({"no": 1})),
                             (Counter({"no": 1}), Counter({"not": 1}))):
        return False
    binding = negative_inclusion_binding(source)
    return binding is not None and binding == negative_inclusion_binding(revised)

# Narrow whole-sentence equivalence: preserve the exact subject and location.
# This exception is limited to the modality cue, not other invariant checks.
_AVAILABILITY_SUBJECT = r"(?:The|the) (?:code|source code|documentation|dataset|data set|report|manual|guide|paper|article|software|file|repository|source files)"
_AVAILABILITY_LOCATION = r"(?:online|at the specified URL|at https?://[A-Za-z0-9][^\s<>\x22\x27()\[\],;!?]*?)"
_AVAILABILITY = re.compile(
    rf"(?P<subject>{_AVAILABILITY_SUBJECT}) is available (?P<location>{_AVAILABILITY_LOCATION})\."
)

def equivalent_availability(source, revised, left, right):
    if (left, right) == (Counter({"can": 1}), Counter()):
        source, revised, left, right = revised, source, right, left
    if left or right != Counter({"can": 1}):
        return False
    m = _AVAILABILITY.fullmatch(source.strip())
    return bool(m and revised.strip() ==
                f"{m['subject']} can be found {m['location']}.")

def compare(source, revised, protected=(), review_logic=False):
    discrepancies = []
    patterns = dict(PATTERNS)
    if review_logic:
        patterns.update(LOGIC_PATTERNS)
    for anchor in protected:
        if anchor:
            patterns[f"protected term {anchor!r}"] = anchor_pattern(anchor)
    src_neg = expand_negative_contractions(source)
    rev_neg = expand_negative_contractions(revised)
    src_time = normalize_timing_phrases(src_neg)
    rev_time = normalize_timing_phrases(rev_neg)
    src_mod = expand_unambiguous_d_for_modality(src_time)
    rev_mod = expand_unambiguous_d_for_modality(rev_time)
    for kind, pattern in patterns.items():
        if kind == "logic cue: negation/exception":
            left, right = extract(kind, pattern, src_neg), extract(kind, pattern, rev_neg)
        elif kind == "logic cue: conditions and timing":
            left, right = extract(kind, pattern, src_time), extract(kind, pattern, rev_time)
        elif kind == "logic cue: modality":
            left, right = extract(kind, pattern, src_mod), extract(kind, pattern, rev_mod)
        else:
            left, right = extract(kind, pattern, source), extract(kind, pattern, revised)
        missing, added = left - right, right - left
        if kind == "logic cue: negation/exception" and equivalent_inclusion_negation(source, revised, left, right):
            continue
        if kind == "logic cue: modality" and equivalent_availability(source, revised, left, right):
            continue
        if kind == "logic cue: quantities and scope" and missing == Counter({"between": 1}) and not added:
            m = re.search(r"\bbetween\s+([\w\s-]+?)\s+and\s+([\w\s-]+?)(?=[.;,]|$)", source, re.I)
            if m and not re.search(r"\d", m.group(0)):
                t1 = set(re.findall(r"[a-z]+", m.group(1).casefold())) - {"the", "a", "an"}
                t2 = set(re.findall(r"[a-z]+", m.group(2).casefold())) - {"the", "a", "an"}
                rev_toks = set(re.findall(r"[a-z]+", revised.casefold()))
                if t1 and t2 and t1.issubset(rev_toks) and t2.issubset(rev_toks):
                    continue
        if missing or added:
            discrepancies.append((kind, missing, added))
    if review_logic:
        discrepancies.extend(relation_changes(source, revised))
    return discrepancies

BLOCK_START = re.compile(r"^\s*(?:#{1,6}\s|[-+*]\s|\d+[.)]\s|\||>\s)")
FENCE_START = re.compile(r"^[ \t]*(`{3,}|~{3,})")
def units(text):
    """Separate paragraphs and Markdown outline rows without splitting a code fence."""
    blocks, buffer, fence = [], [], None
    def flush():
        if buffer:
            blocks.append("\n".join(buffer))
            buffer.clear()
    for line in text.splitlines():
        match = FENCE_START.match(line)
        if fence:
            buffer.append(line)
            if match and line.strip() == fence:
                flush()
                fence = None
        elif match:
            flush()
            fence = match.group(1)
            buffer.append(line)
        elif not line.strip():
            flush()
        elif BLOCK_START.match(line):
            flush()
            buffer.append(line)
        else:
            buffer.append(line)
    flush()
    return blocks

def structure(text):
    """Return outline marker sequence, not a full document parse."""
    result = []
    fence = None
    for line in text.splitlines():
        match = FENCE_START.match(line)
        if fence:
            if match and line.strip() == fence:
                fence = None
            continue
        if match:
            fence = match.group(1)
            result.append("fenced block")
            continue
        stripped = line.lstrip()
        marker = re.match(r"(#{1,6})\s", stripped)
        if marker:
            result.append("heading:" + marker.group(1))
        elif re.match(r"[-+*]\s", stripped):
            result.append("bullet")
        elif re.match(r"\d+[.)]\s", stripped):
            result.append("numbered item")
        elif stripped.startswith("|"):
            result.append("table row")
        elif re.match(r">\s", stripped):
            result.append("blockquote")
    return result

def normalized(text):
    return " ".join(text.split())

def load_aligned_pairs(path, source, revised):
    """Validate complete ordered coverage of exact user-aligned source/candidate units.

    This checks textual coverage, not the correctness of sentence segmentation.
    Each nonempty pair must contain the exact corresponding source/candidate text;
    a whitespace-only difference between the concatenated units and files is permitted.
    """
    pairs = json.loads(path.read_text(encoding="utf-8-sig"))
    if not isinstance(pairs, list) or not pairs:
        raise ValueError("aligned-pairs must be a nonempty JSON array")
    for n, pair in enumerate(pairs, 1):
        if (not isinstance(pair, dict) or set(pair) != {"source", "revision"}
            or any(not isinstance(pair[k], str) or not pair[k].strip()
                   for k in ("source", "revision"))):
            raise ValueError(f"pair {n} must have nonempty source and revision strings only")
    for field, expected in (("source", source), ("revision", revised)):
        joined = " ".join(pair[field] for pair in pairs)
        if normalized(joined) != normalized(expected):
            raise ValueError(f"aligned {field} does not cover the exact {field} file in order")
    return pairs

def describe(counter):
    return ", ".join(f"{value!r} (x{count})" for value, count in counter.items())

def show(issues, heading):
    if not issues:
        return
    print(f"\n{heading}")
    for kind, missing, added in issues:
        print(f"{kind}:")
        if missing:
            print(f"  Missing or changed: {describe(missing)}")
        if added:
            print(f"  Added or changed:   {describe(added)}")

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("source", type=Path)
    p.add_argument("revision", type=Path)
    p.add_argument("--scope", choices=("document", "blocks"), default="document",
                   help="also compare aligned source paragraphs/list items (recommended for strict edits)")
    p.add_argument("--protect", action="append", default=[], metavar="TERM",
                   help="check exact source-specific words/phrases; can repeat")
    p.add_argument("--protect-file", type=Path, metavar="TERMS.json",
                   help="JSON array of exact source-selected technical terms, names, and other phrases")
    p.add_argument("--aligned-pairs", type=Path, metavar="PAIRS.json",
                   help="check exact, ordered source/revision unit pairs (one sentence or other discrete unit per object)")
    p.add_argument("--review-logic", action="store_true",
                   help="also flag number words, ordinals, directions, effect direction, modality, negation, scope and condition cues")
    args = p.parse_args()
    try:
        source = args.source.read_text(encoding="utf-8-sig")
        revised = args.revision.read_text(encoding="utf-8-sig")
    except (OSError, UnicodeError) as error:
        p.error(str(error))
    try:
        terms = load_protected_terms(args.protect_file, args.protect, source)
    except (OSError, UnicodeError, ValueError) as error:
        print(f"Protected-anchor error: {error}", file=sys.stderr)
        return 2
    issues = compare(source, revised, terms, args.review_logic)
    flagged = bool(issues)
    show(issues, "Document-level literal differences")
    if args.scope == "blocks":
        left, right = units(source), units(revised)
        a, b = structure(source), structure(revised)
        if a != b:
            flagged = True
            print("\nOutline structure changed; verify headings, bullets, table rows, or code blocks.")
        if len(left) != len(right):
            flagged = True
            print(f"\nText-unit counts differ ({len(left)} source / {len(right)} revision); manually align all units, then check coverage and anchors.")
        else:
            for n, (s, r) in enumerate(zip(left, right), 1):
                matches = compare(s, r, terms, args.review_logic)
                if matches:
                    flagged = True
                    show(matches, f"Aligned text unit {n}")
    if args.aligned_pairs:
        try:
            pairs = load_aligned_pairs(args.aligned_pairs, source, revised)
        except (OSError, UnicodeError, ValueError) as error:
            print(f"\nAlignment error: {error}", file=sys.stderr)
            return 2
        for n, pair in enumerate(pairs, 1):
            matches = compare(pair["source"], pair["revision"], terms, args.review_logic)
            if matches:
                flagged = True
                show(matches, f"Exact aligned pair {n}")
        print(f"\nChecked {len(pairs)} ordered aligned pairs covering source and revision.")
    if flagged:
        print("\nReview the flags. Some are harmless formatting/authorised changes. Confirm meaning, relationships and coverage independently.")
        return 1
    print("No changes detected in scanned anchors. This does not verify meaning, scope, citation binding, factual truth, or completeness.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
