"""Catalogo dei comandi ricavato dalla reference Nexus."""

import copy
import html
import re

from content import CATEGORY_INTRO, EDITORIAL, RECIPES


def plain(s):
    s = re.sub(r"<br\s*/?>", "\n", s, flags=re.I)
    s = re.sub(r"<div[^>]*>|</div>", "", s)
    s = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", s)
    return html.unescape(
        s.replace("\\|", "|").replace("`", "").replace("**", "").strip()
    )


def cells(line):
    return [s.strip() for s in re.split(r"(?<!\\)\|", line.strip().strip("|"))]


CATEGORIES = [
    {
        "id": "basics",
        "title": "Aiuto e build",
        "group": "Gestione del nodo",
        "short": "Versione, identità e capacità compilate",
        "icon": "info",
        "section": 2,
    },
    {
        "id": "security",
        "title": "Accesso e sicurezza",
        "group": "Gestione del nodo",
        "short": "Firme, chiavi, canali fidati e replay",
        "icon": "shield",
        "section": 5,
    },
    {
        "id": "nodes",
        "title": "Nodi e identità",
        "group": "Gestione del nodo",
        "short": "Database, nomi, preferiti e ignorati",
        "icon": "nodes",
        "section": 8,
    },
    {
        "id": "channels",
        "title": "Canali e configurazione",
        "group": "Gestione del nodo",
        "short": "Canali, PSK e configurazione Meshtastic",
        "icon": "sliders",
        "section": 12,
    },
    {
        "id": "automation",
        "title": "Automazioni",
        "group": "Gestione del nodo",
        "short": "Macro, attività pianificate e soglie di tensione",
        "icon": "clock",
        "section": 15,
    },
    {
        "id": "storage",
        "title": "Salvataggi",
        "group": "Gestione del nodo",
        "short": "Vault, differenze e scritture sulla flash",
        "icon": "disk",
        "section": 11,
    },
    {
        "id": "system",
        "title": "Sistema e file",
        "group": "Gestione del nodo",
        "short": "Orologio, riavvio e filesystem",
        "icon": "terminal",
        "section": 16,
    },
    {
        "id": "firewall",
        "title": "Filtri e rate limit",
        "group": "Traffico mesh",
        "short": "Filtri RX/TX, payload, canali e relay",
        "icon": "filter",
        "section": 3,
    },
    {
        "id": "routing",
        "title": "Routing e hop",
        "group": "Traffico mesh",
        "short": "Zero-hop, maschere e ritrasmissione",
        "icon": "route",
        "section": 4,
    },
    {
        "id": "messaging",
        "title": "Messaggi e MQTT",
        "group": "Traffico mesh",
        "short": "Testi, DM, ping, avvisi e integrazione MQTT",
        "icon": "message",
        "section": 14,
    },
    {
        "id": "observation",
        "title": "Segnali e statistiche",
        "group": "Osservazione",
        "short": "RSSI, scansioni, percorsi e volumi di traffico",
        "icon": "activity",
        "section": 9,
    },
    {
        "id": "watch",
        "title": "Monitoraggio WATCH",
        "group": "Osservazione",
        "short": "Statistiche continuative per massimo 8 nodi",
        "icon": "eye",
        "section": 10,
    },
    {
        "id": "sensors",
        "title": "Sensori e hardware",
        "group": "Osservazione",
        "short": "Alimentazione, ambiente, GPIO e memoria",
        "icon": "chip",
        "section": 13,
    },
    {
        "id": "radio",
        "title": "Modem e radio",
        "group": "Radio e protocolli",
        "short": "Preset, frequenza, potenza e modulazione",
        "icon": "radio",
        "section": 7,
    },
    {
        "id": "split",
        "title": "SPLIT e TIER",
        "group": "Radio e protocolli",
        "short": "Due preset oppure più SF sulla stessa frequenza",
        "icon": "layers",
        "section": 7,
    },
    {
        "id": "jencore",
        "title": "JenCore / MeshCore",
        "group": "Radio e protocolli",
        "short": "Companion, contatti, regioni e relay MeshCore",
        "icon": "bridge",
        "section": 7,
    },
    {
        "id": "rnode",
        "title": "JenRNode / Reticulum",
        "group": "Radio e protocolli",
        "short": "RNode e KISS via TCP o BLE",
        "icon": "network",
        "section": 7,
    },
    {
        "id": "jenwan",
        "title": "JenWAN / LoRaWAN",
        "group": "Radio e protocolli",
        "short": "Provisioning e telemetria LoRaWAN Class A",
        "icon": "cloud",
        "section": 18,
    },
]
BASE_CAT = {
    2: "basics",
    3: "firewall",
    4: "routing",
    5: "security",
    6: "routing",
    7: "radio",
    8: "nodes",
    9: "observation",
    10: "watch",
    11: "storage",
    12: "channels",
    13: "sensors",
    14: "messaging",
    15: "automation",
    16: "system",
    18: "jenwan",
}
MOVES = {
    "security": ["SKEY", "TRUSTED", "ADMINS"],
    "nodes": [
        "FAV",
        "UNFAV",
        "FFAV",
        "FUNFAV",
        "FAVS",
        "IGNORE",
        "UNIGNORE",
        "FIGNORE",
        "FUNIGNORE",
        "IGNORED",
        "DELNODE",
    ],
    "routing": ["SETREBROADCAST", "CLIENTALWAYS", "BASETEXTS"],
    "firewall": ["RATELIMIT", "RATELIMITSTAT", "TM"],
    "automation": ["VOLT"],
    "split": ["SPLIT", "TIER", "LR2021_SF", "APC"],
    "jencore": ["JENCORE"],
    "rnode": ["JRNODE"],
    "sensors": ["ACC", "HW", "POS"],
}

DOCUMENTED_ALIASES = {
    "CHASH": ["CHHASHES"],
    "OKTOMQTT": ["OKMQTT", "OMQ"],
    "SENDMYNODE": ["SMN", "SMI", "SENDMYINFO", "SENDNODE", "SN"],
    "MACRO": ["MR"],
}
COMMAND_CATEGORIES = {
    command: category for category, commands in MOVES.items() for command in commands
}


def split_sections(source):
    return {
        int(match.group(1)): match.group(2)
        for match in re.finditer(
            r"^## (\d+)\. (.*?)(?=^## \d+\. |\Z)", source, re.M | re.S
        )
    }


def load_catalog(source, reference_commit):
    sections = split_sections(source)
    records = {}

    def add(name, section, syntax, desc, aliases=None, output="", heading=""):
        name = name.strip().upper()
        if not re.fullmatch(r"[A-Z0-9_-]+", name):
            return
        rec = records.setdefault(
            name,
            {
                "id": name,
                "name": name,
                "section": section,
                "aliases": [],
                "variants": [],
                "heading": plain(heading),
            },
        )
        for alias in aliases or []:
            alias = plain(alias).split(" ")[0]
            if (
                re.fullmatch(r"[A-Z0-9_-]+", alias)
                and alias != name
                and alias not in rec["aliases"]
            ):
                rec["aliases"].append(alias)
        forms = re.findall(r"`([^`]+)`", syntax)
        forms = [
            plain(f) for f in forms if re.match(r"^[A-Z][A-Z0-9_-]*(?:\s|$)", plain(f))
        ]
        if not forms:
            raw = plain(syntax)
            forms = [raw] if re.match(r"^[A-Z][A-Z0-9_-]*(?:\s|$)", raw) else [name]
        variant = {
            "syntax": plain(syntax),
            "forms": forms,
            "description": plain(desc),
            "output": plain(output),
        }
        if variant["syntax"] and not any(
            x["syntax"] == variant["syntax"] for x in rec["variants"]
        ):
            rec["variants"].append(variant)

    for section, body in sections.items():
        if section in (1, 17):
            continue
        lines = body.splitlines()
        i = 0
        heading = ""
        previous = None
        while i < len(lines):
            line = lines[i]
            if line.startswith("#"):
                heading = line.lstrip("# ").strip()
            if not (
                line.startswith("|")
                and i + 1 < len(lines)
                and re.match(r"^\|[\s:|\-]+\|?$", lines[i + 1])
            ):
                i += 1
                continue
            header = [plain(x).lower() for x in cells(line)]
            rows = []
            i += 2
            while i < len(lines) and lines[i].startswith("|"):
                rows.append(cells(lines[i]))
                i += 1
            is_main = header and header[0] == "command" and len(header) >= 3
            is_sub = header and header[0] == "subcommand"
            is_jw = section == 18 and header and header[0] == "command"
            is_split = (
                section == 7
                and header
                and header[0] == "mode"
                and len(header) > 1
                and header[1] == "command"
            )
            if is_main:
                previous = None
                for row in rows:
                    row += [""] * (4 - len(row))
                    if row[0]:
                        words = re.findall(r"`([^`]+)`", row[0])
                        raw = words[0] if words else plain(row[0])
                        name = raw.split()[0].upper()
                        previous = name
                        aliases = words[1:]
                    else:
                        name = previous
                        aliases = []
                    if not name:
                        continue
                    syntax = (
                        row[0] if name == "INVALID" and "<RULE>" in row[0] else row[1]
                    )
                    add(name, section, syntax, row[2], aliases, row[3], heading)
            elif is_split:
                for row in rows:
                    if len(row) > 4:
                        add("SPLIT", section, row[1], row[4], heading=heading)
            elif is_jw:
                for row in rows:
                    if len(row) > 1:
                        add(
                            "JW",
                            section,
                            row[0],
                            row[1],
                            ["LW", "JENWAN"],
                            heading=heading,
                        )
            elif is_sub and section in (4, 7):
                if section == 4:
                    for row in rows:
                        if len(row) > 2:
                            add("ZH", 4, row[1], row[2], heading=heading)
                elif "7.2" in heading or "7.3" in heading or "7.4" in heading:
                    name = (
                        "TIER"
                        if "7.2" in heading
                        else "JENCORE" if "7.3" in heading else "JRNODE"
                    )
                    for row in rows:
                        if len(row) > 1:
                            add(name, 7, row[0], row[1], heading=heading)

    missing = sorted(set(records) - set(EDITORIAL))
    if missing:
        raise ValueError("Descrizioni mancanti: " + ", ".join(missing))
    for key, rec in records.items():
        rec["category"] = BASE_CAT[rec["section"]]
        rec["category"] = COMMAND_CATEGORIES.get(key, rec["category"])
        rec["description"] = EDITORIAL[key]["description"]
        rec["tips"] = EDITORIAL.get(key, {}).get("tips", [])
        rec["examples"] = EDITORIAL.get(key, {}).get("examples", [])
        rec["badges"] = EDITORIAL.get(key, {}).get("badges", [])
        rec["related"] = EDITORIAL.get(key, {}).get("related", [])
        for variant in rec["variants"]:
            forms = []
            for form in variant["forms"]:
                if key == "JENCORE" and form == "ID":
                    form = "JENCORE ID"
                if key == "JRNODE" and form == "SF":
                    form = "JRNODE SF <5-12>"
                pending = [form]
                while True:
                    expanded = []
                    changed = False
                    for candidate in pending:
                        choice = re.search(
                            r"(?<= )([A-Z][A-Z_]+(?:\|[A-Z][A-Z_]+)+)(?=\s|$)",
                            candidate,
                        )
                        if choice:
                            expanded.extend(
                                candidate[: choice.start()]
                                + option
                                + candidate[choice.end() :]
                                for option in choice.group().split("|")
                            )
                            changed = True
                        else:
                            expanded.append(candidate)
                    pending = expanded
                    if not changed:
                        break
                forms.extend(pending)
            variant["forms"] = list(dict.fromkeys(forms))
        for alias in DOCUMENTED_ALIASES.get(key, []):
            if alias not in rec["aliases"]:
                rec["aliases"].append(alias)
        rec["sourceUrl"] = (
            f"https://github.com/arkanet/jentastic/blob/{reference_commit}/docs/nexus-commands.md"
        )
        rec["search"] = " ".join(
            [
                key,
                *rec["aliases"],
                rec["description"],
                *rec["tips"],
                *[v["syntax"] for v in rec["variants"]],
            ]
        ).lower()

    categories = copy.deepcopy(CATEGORIES)
    for category in categories:
        category["intro"] = CATEGORY_INTRO.get(category["id"], category["short"])
        category["count"] = sum(
            record["category"] == category["id"] for record in records.values()
        )
    return {
        "categories": categories,
        "commands": list(records.values()),
        "recipes": RECIPES,
        "reference": {
            str(key): render_reference(value)
            for key, value in sections.items()
            if key != 17
        },
    }


def render_reference(text):
    text = re.sub(r"<br\s*/?>", " / ", text, flags=re.I)

    def inline(s):
        s = html.escape(s)
        s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
        s = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", s)
        s = re.sub(
            r"\[([^\]]+)\]\((https://[^)]+)\)",
            r'<a href="\2" target="_blank" rel="noreferrer">\1</a>',
            s,
        )
        return s

    out = []
    code = False
    buffer = []
    in_table = False
    for line in text.splitlines():
        if line.startswith("```"):
            if code:
                out.append(
                    '<pre class="reference-code"><code>'
                    + html.escape("\n".join(buffer))
                    + "</code></pre>"
                )
                buffer = []
            code = not code
            continue
        if code:
            buffer.append(line)
            continue
        if line.startswith("|"):
            if re.match(r"^\|[\s:|\-]+\|?$", line):
                continue
            if not in_table:
                out.append('<div class="table-scroll"><table>')
                in_table = True
            out.append(
                "<tr>"
                + "".join(
                    "<td>" + inline(c.replace("\\|", "|")) + "</td>"
                    for c in cells(line)
                )
                + "</tr>"
            )
            continue
        if in_table:
            out.append("</table></div>")
            in_table = False
        if re.match(r"^#{1,6} ", line):
            out.append("<h4>" + inline(line.lstrip("# ")) + "</h4>")
        elif line.strip() in ("---", "<div align=center>", "</div>"):
            continue
        elif line.strip():
            out.append("<p>" + inline(line) + "</p>")
    if in_table:
        out.append("</table></div>")
    return "\n".join(out)
