"""Export only weekly token counts from a local T3 usage summary."""
from collections import Counter
from datetime import date, datetime, timedelta
from zoneinfo import ZoneInfo
from pathlib import Path
import json
import sys

source = Path(sys.argv[1]) if len(sys.argv) > 1 else Path.home() / ".t3/userdata/usage-summary-cache-v1.json"
entries = json.loads(source.read_text())["entries"]
summary = max((entry["summary"] for entry in entries), key=lambda s: s["readAt"])
if summary["timeZone"] != "Europe/Berlin":
    raise ValueError("Select Berlin time before exporting")
start = date.fromisoformat(summary["sinceDay"])
end = date.fromisoformat(summary["untilDay"])
names = {
    "gpt-5.6-luna": "GPT-5.6 Luna",
    "gpt-6-astra": "GPT-6 Astra",
    "gpt-6-sol": "GPT-6 Sol",
    "gemini-4-neon": "Gemini 4 Neon",
    "claude-opus-5-5": "Opus 5.5",
    "gpt-6.2-sol": "GPT-6.2 Sol",
    "gpt-6.1-sol": "GPT-6.1 Sol",
    "claude-sonnet-5-5": "Sonnet 5.5",

    "antigravity-unknown": "Unidentified",
    "claude-haiku-5-5": "Haiku 5.5",
    "gpt-5.6-sol": "GPT-5.6 Sol",
    "gpt-5.6-terra": "GPT-5.6 Terra",
    "gpt-6-luna": "GPT-6 Luna",
    "gpt-6.1-terra": "GPT-6.1 Terra",
    "gpt-6.3-astra": "GPT-6.3 Astra",
}
zone = ZoneInfo(summary["timeZone"])
year = date(end.year, 1, 1)
days = (date(end.year + 1, 1, 1) - year).days
volumes = Counter()
weeks = {}
first_day = max(start, year)


def record(day, model, tokens):
    global first_day
    first_day = min(day, first_day)
    monday = day - timedelta(days=day.weekday())
    weeks.setdefault(monday, Counter())[model] += tokens
    volumes[model] += tokens


# Local history before the first T3 snapshot is Codex-only. Ignore repeated
# usage reports and identical events copied into forked sessions.
seen = set()
for path in sorted((Path.home() / ".codex/sessions" / str(end.year)).glob("*/*/*.jsonl")):
    if path.name[8:18] > str(start):
        continue
    model = None
    previous = None
    with path.open("rb") as stream:
        for line in stream:
            if b'"type":"turn_context"' in line[:150]:
                model = json.loads(line)["payload"].get("model")
            elif b'"type":"token_count"' in line[:200]:
                event = json.loads(line)
                info = event["payload"].get("info")
                if not info or not model:
                    continue
                total = info["total_token_usage"]["total_tokens"]
                if total == previous:
                    continue
                previous = total
                day = datetime.fromisoformat(event["timestamp"]).astimezone(zone).date()
                key = (event["timestamp"], model, total)
                if year <= day < start and key not in seen:
                    seen.add(key)
                    usage = info["last_token_usage"]
                    record(day, names[model], usage["input_tokens"] + usage["output_tokens"])

for bucket in summary["buckets"]:
    day = date.fromisoformat(bucket["day"])
    if max(start, year) <= day <= end:
        key = bucket["model"].removesuffix("-high").removesuffix("-low")
        totals = bucket["totals"]
        record(day, names[key], sum(totals[k] for k in (
            "uncachedInputTokens", "cachedInputTokens", "cacheCreationTokens", "outputTokens"
        )))

models = [name for name, _ in volumes.most_common()]
data = {"models": models, "until": str(end), "since": str(first_day),
        "summaryStart": str(start), "days": days, "weeks": []}
for monday, counts in sorted(weeks.items()):
    first, last = max(monday, first_day), min(monday + timedelta(days=6), end)
    data["weeks"].append({"label": f"{first:%d %b} – {last:%d %b}",
                          "offset": (first - year).days,
                          "tokens": [counts[m] for m in models]})
Path(__file__).resolve().parents[1].joinpath("data/usage.json").write_text(json.dumps(data, indent=2) + "\n")
