# Matched context pilot (#26)

Twelve observed local generations on four synthetic tasks. Every strategy verified **two of four**. No strategy won on both the exception and the handoff. The full packet recovered both citations on the cleanroom exception. Both shorter packets answered green but omitted C. On handoff the full packet added the obsolete plan F, while both selections cited only E. All three missed the summer approval pair, even with the entire chain present. All handled stale guidance.

|Packet|Verified|Total tokens|Wall ms|Tokens per verified outcome|Wall ms per verified outcome|
|---|---:|---:|---:|---:|---:|
|Full eligible|2/4|1004|10557|502|5278.5|
|Curated proxy|2/4|476|1716|238|858|
|Scoped|2/4|489|1831|244.5|915.5|

Totals include failures. Ollama counts include bootstrap instructions, task, notes and generated tokens. Wall time spans selection through response, including 9110 ms on the first full request with model load. Prefix caching and order confound timing. Human review minutes per outcome are unknown in every arm. An agent fixed the curated pairs before running. Human selection remains untested.

## Replay

From this directory, run `python3 -B pilot.py` for the individual scores, missing citations, token counts and elapsed milliseconds. Inspect `pilot.jsonl` for every output, including wrong answers and extra citations. With the pinned model already available, start `OLLAMA_HOST=127.0.0.1:11639 OLLAMA_NO_CLOUD=1 ollama serve` and run `python3 -B pilot.py --run > /tmp/context-rerun.jsonl` for an independent sample. The pilot used Ollama 0.40.3 on one Apple Silicon host. Sampling can vary across hosts.

The frozen design fixes model digest, seed, prompt, context limit, output budget and rotation. Each stateless call receives only the selected packet and question with no tools. Scoped selection takes the two highest distinct word overlaps with ties in corpus order. The separate oracle never enters the model prompt. Exact unordered answer and citation lists must both match, and every citation must appear in the packet. The exception requires the default and its override. These are strict protocol decisions, not human assessments.

This exploratory pilot borrows matched arms and separate outcome checks from Study F. It stays outside the Study A–F datasets. It tests packet selection only. It cannot establish effects on coding, actual transfers between agents, review effort or governance products. [Prior work on repository instructions](https://arxiv.org/abs/2602.11988) does not validate this pilot or any product.
