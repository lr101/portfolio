"""Export only weekly token counts from a local T3 usage summary."""
from collections import Counter
from datetime import date, timedelta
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
volumes = Counter()
weeks = {}
monday = start - timedelta(days=start.weekday())
while monday <= end:
    weeks[monday] = Counter()
    monday += timedelta(days=7)
for bucket in summary["buckets"]:
    day = date.fromisoformat(bucket["day"])
    if not start <= day <= end:
        raise ValueError("Unexpected date")
    week = weeks[day - timedelta(days=day.weekday())]
    key = bucket["model"].removesuffix("-high").removesuffix("-low")
    model = names[key]  # Review new labels before publishing them.
    totals = bucket["totals"]
    tokens = sum(totals[k] for k in (
        "uncachedInputTokens", "cachedInputTokens", "cacheCreationTokens", "outputTokens"
    ))
    week[model] += tokens
    volumes[model] += tokens

models = [name for name, _ in volumes.most_common()]
data = {"models": models, "until": str(end), "weeks": []}
for monday, counts in weeks.items():
    first, last = max(monday, start), min(monday + timedelta(days=6), end)
    row = {"label": f"{first:%d %b} – {last:%d %b}", "partial": first > monday or last >= end}
    row["tokens"] = [counts[m] for m in models]
    data["weeks"].append(row)
Path(__file__).resolve().parents[1].joinpath("data/usage.json").write_text(json.dumps(data, indent=2) + "\n")
