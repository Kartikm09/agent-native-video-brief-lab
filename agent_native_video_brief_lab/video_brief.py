from __future__ import annotations

from typing import Any


def build_timeline(brief: dict[str, Any]) -> dict[str, Any]:
    scenes = brief.get("scenes", [])
    cursor = 0
    timeline = []
    captions = []
    assets = []
    for index, scene in enumerate(scenes, start=1):
        duration = int(scene.get("duration_seconds", 6))
        clip_id = f"scene-{index:02d}"
        timeline.append({
            "id": clip_id,
            "start": cursor,
            "end": cursor + duration,
            "visual": scene.get("visual", "screen recording placeholder"),
            "narration": scene.get("narration", ""),
            "transition": scene.get("transition", "cut"),
        })
        captions.append({"start": cursor, "end": cursor + duration, "text": scene.get("narration", "")})
        for asset in scene.get("assets", []):
            assets.append({"scene": clip_id, **asset})
        cursor += duration
    return {"title": brief.get("title", "Untitled video"), "duration_seconds": cursor, "timeline": timeline, "captions": captions, "assets": assets}


def qa_timeline(timeline: dict[str, Any], max_seconds: int = 90) -> dict[str, Any]:
    warnings: list[str] = []
    if timeline["duration_seconds"] > max_seconds:
        warnings.append("timeline exceeds target short-form duration")
    if not timeline["timeline"]:
        warnings.append("timeline has no scenes")
    for asset in timeline.get("assets", []):
        if not asset.get("source"):
            warnings.append(f"{asset.get('scene')}: missing asset source")
        if not asset.get("license"):
            warnings.append(f"{asset.get('scene')}: missing asset license")
    return {"passed": not warnings, "warnings": warnings, "duration_seconds": timeline["duration_seconds"]}
