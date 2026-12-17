#!/usr/bin/env python3
"""Send one sub-task to the local LLM (qwen3.8:27b via Ollama) and print its answer.
Usage: python3 ask_local.py <file-containing-the-subtask-prompt>
Each call is a fresh, single-turn chat (the local model has no memory between calls)."""
import json, sys, time, urllib.request, pathlib
prompt = pathlib.Path(sys.argv[1]).read_text()
body = {"model": "qwen3.8:27b", "stream": False, "think": True,
        "messages": [{"role": "user", "content": prompt}], "options": {"num_ctx": 32768}}
t = time.time()
req = urllib.request.Request("http://localhost:11434/api/chat", json.dumps(body).encode(), {"Content-Type": "application/json"})
r = json.load(urllib.request.urlopen(req, timeout=3600))
log = pathlib.Path(__file__).with_name("local_calls.jsonl")
with log.open("a") as f:
    f.write(json.dumps({"prompt_file": sys.argv[1], "in": r.get("prompt_eval_count"), "out": r.get("eval_count"),
                        "done": r.get("done_reason"), "secs": round(time.time() - t, 1),
                        "prompt": prompt, "answer": r["message"].get("content", ""),
                        "thinking_chars": len(r["message"].get("thinking", ""))}) + "\n")
ans = r["message"].get("content", "")
if not ans:
    print(f"[LOCAL MODEL RETURNED NO ANSWER: done_reason={r.get('done_reason')}, out_tokens={r.get('eval_count')} — it ran out of room while thinking. Make the sub-task smaller.]")
else:
    print(ans)
print(f"\n[local stats: {r.get('prompt_eval_count')} in / {r.get('eval_count')} out tokens, {round(time.time()-t)}s, done={r.get('done_reason')}]")
