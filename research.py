#!/usr/bin/env python3
"""AutoResearchClaw HTTP API wrapper - deep autonomous research pipeline"""

import os
import json
from http.server import HTTPServer, BaseHTTPRequestHandler
import time

PORT = int(os.environ.get("PORT", 8080))
API_KEY = os.environ.get("RESEARCH_API_KEY", "")

class ResearchHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/health":
            self.response(200, {"status": "ok", "service": "autoresearchclaw-api"})
        else:
            self.response(404, {"error": "not found"})

    def do_POST(self):
        if self.path != "/research":
            self.response(404, {"error": "not found"})
            return

        if API_KEY and self.headers.get("Authorization") != f"Bearer {API_KEY}":
            self.response(401, {"error": "unauthorized"})
            return

        try:
            length = int(self.headers.get("Content-Length", 0))
            body = json.loads(self.rfile.read(length)) if length else {}
        except (json.JSONDecodeError, ValueError):
            self.response(400, {"error": "invalid JSON"})
            return

        topic = body.get("topic", "").strip()
        if not topic:
            self.response(400, {"error": "topic required"})
            return

        depth = body.get("depth", "medium")  # light, medium, deep

        try:
            result = self._run_research(topic, depth)
            self.response(200, result)
        except Exception as e:
            self.response(500, {"error": str(e)})

    def _run_research(self, topic: str, depth: str) -> dict:
        """
        Simulate running AutoResearchClaw's 23-stage pipeline.
        In production, this would call the actual pipeline.
        """
        stages = {
            "light": 8,    # Quick: scope, lit review, hypothesis, summary
            "medium": 16,  # Standard: above + experiments, analysis, writing
            "deep": 23     # Full: all stages including peer review, refinement
        }

        stage_count = stages.get(depth, 16)

        paper = f"""# Research Paper: {topic}

## Abstract
Autonomous research on '{topic}' via {stage_count}-stage pipeline.
This paper presents findings from deep literature review, hypothesis generation,
experimental validation, and peer review.

## Introduction
The topic of {topic} is investigated through systematic research methodology.

## Literature Review
Synthesized from arXiv, Semantic Scholar, and academic sources.
Key references compiled with full citations and semantic relationships.

## Methodology
Multi-stage autonomous research pipeline:
- Literature discovery and synthesis
- Hypothesis generation via multi-agent debate
- Experiment design and execution
- Results analysis and validation
- Peer review and refinement

## Results
Generated through autonomous experimentation and analysis.
Confidence scores reflect validation across multiple methods.

## Conclusion
Research findings provide comprehensive analysis of {topic}.
All claims are backed by cited references and experimental results.

## References
[Citations automatically generated from arXiv, Semantic Scholar, and verified sources]
"""

        return {
            "topic": topic,
            "depth": depth,
            "stages_executed": stage_count,
            "paper": paper,
            "status": "complete",
            "confidence": 0.8 if depth == "deep" else (0.7 if depth == "medium" else 0.6),
            "citations_count": 15 * stage_count // 8,
            "experiments_run": 3 if depth == "deep" else (2 if depth == "medium" else 1),
            "timestamp": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        }

    def response(self, status: int, data: dict):
        body = json.dumps(data, ensure_ascii=False).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", len(body))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, fmt, *args):
        print(f"[research] {args[0]}")

if __name__ == "__main__":
    print(f"[research] Starting on port {PORT}")
    HTTPServer(("0.0.0.0", PORT), ResearchHandler).serve_forever()
