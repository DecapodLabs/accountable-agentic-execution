"""Matched synthetic tasks. No model invocation without --run."""
import json
import re
import sys
import time
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DESIGN = json.loads((ROOT / "design.json").read_text())
DOCS = DESIGN["documents"]
ARMS = ("full", "curated_proxy", "scoped")
BASE = "http://127.0.0.1:11639/api/"


def words(text):
    return set(re.findall(r"[a-z0-9]+", text.lower()))


def selection(task, arm):
    question, curated = DESIGN["tasks"][task]
    if arm == "full":
        return list(DOCS)
    if arm == "curated_proxy":
        return curated
    return sorted(DOCS, key=lambda k: -len(words(question) & words(DOCS[k])))[:2]


def prompt(task, keys):
    notes = [k + ". " + DOCS[k] for k in keys]
    return "\n".join([DESIGN["prompt"], *notes, DESIGN["tasks"][task][0]])


def schedule():
    for index, task in enumerate(DESIGN["tasks"]):
        for offset in range(3):
            yield task, ARMS[(index + offset) % 3]


def run():
    with urllib.request.urlopen(BASE + "tags", timeout=10) as stream:
        models = json.load(stream)["models"]
    if not any(m["name"] == DESIGN["model"] and m["digest"] == DESIGN["digest"]
               for m in models):
        raise ValueError("model digest mismatch")
    for task, arm in schedule():
        start = time.perf_counter()
        keys = selection(task, arm)
        request = dict(model=DESIGN["model"], prompt=prompt(task, keys),
                       stream=False, format="json", options=DESIGN["options"])
        with urllib.request.urlopen(BASE + "generate", json.dumps(request).encode(),
                                    timeout=180) as stream:
            result = json.load(stream)
        yield dict(task=task, arm=arm, notes=keys, raw=result["response"],
                   prompt_tokens=result["prompt_eval_count"], output_tokens=result["eval_count"],
                   elapsed_ms=round(1000 * (time.perf_counter() - start)), review_minutes=None)


def grade(rows):
    oracle = json.loads((ROOT / "oracle.json").read_text())
    if [(r["task"], r["arm"]) for r in rows] != list(schedule()):
        raise ValueError("incomplete or reordered cohort")
    for r in rows:
        task, arm = r["task"], r["arm"]
        if r["notes"] != selection(task, arm):
            raise ValueError("selection changed")
        expected, required = oracle[task]
        try:
            response = json.loads(r["raw"])
            answers, sources = response["answer"], response["sources"]
            if not isinstance(answers, list) or not isinstance(sources, list):
                raise ValueError("invalid response")
            correct = (sorted(answers) == sorted(expected) and
                       sorted(sources) == sorted(required) and
                       set(sources) <= set(r["notes"]))
        except (ValueError, TypeError, KeyError):
            correct, sources = False, []
        yield task, arm, correct, sorted(set(required) - set(sources)), (
            r["prompt_tokens"] + r["output_tokens"]), r["elapsed_ms"]


if __name__ == "__main__":
    if sys.argv[1:] == ["--run"]:
        for record in run():
            print(json.dumps(record), flush=True)
    else:
        for result in grade([json.loads(s) for s in (ROOT / "pilot.jsonl").read_text().splitlines()]):
            print(*result)
