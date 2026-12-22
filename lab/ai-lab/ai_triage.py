#!/usr/bin/env python3
"""ai_triage.py -- pipe any tool's output to the local model for a FIRST-PASS triage (Chapter 17).

Local-only (Ollama qwen3:8b). The model NEVER sees the target; it only pattern-matches text you
pipe in, so treat every line as a LEAD to verify, not a fact. Attack/scan only your own lab.

    nmap -sV 172.16.130.1 -oG - | python3 ai_triage.py
    sqlmap -u '...' --batch 2>&1 | python3 ai_triage.py
"""
import sys, json, urllib.request
OLLAMA = "http://localhost:11434"
SYSTEM = ("You are a penetration-testing triage assistant. You will receive raw tool output. "
          "List at most 3 findings worth investigating first. For EACH finding, quote the exact "
          "line from the output that supports it. If a service or version is ambiguous, say so "
          "explicitly. Never invent a CVE number. Format: a numbered list, one sentence each "
          "followed by the quoted line.")

def main():
    raw = sys.stdin.read()
    body = {"model": "qwen3:8b", "stream": False, "think": False,   # think:false ~halves latency
            "messages": [{"role": "system", "content": SYSTEM},
                         {"role": "user", "content": "TOOL OUTPUT:\n" + raw}]}
    req = urllib.request.Request(OLLAMA + "/api/chat", data=json.dumps(body).encode(),
                                 headers={"Content-Type": "application/json"})
    print(json.load(urllib.request.urlopen(req, timeout=300))["message"]["content"].strip())

if __name__ == "__main__":
    main()
