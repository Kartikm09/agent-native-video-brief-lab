from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from agent_native_video_brief_lab import build_timeline, qa_timeline

path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("data/sample_brief.json")
brief = json.loads(path.read_text(encoding="utf-8"))
timeline = build_timeline(brief)
print(json.dumps({"timeline": timeline, "qa": qa_timeline(timeline)}, indent=2, sort_keys=True))
