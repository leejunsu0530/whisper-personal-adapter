from typing import Any, Iterator
from pathlib import Path
from dataclasses import dataclass, asdict
import json


@dataclass
class AudioTextRecord:
    id: str
    video_url: str
    start: float
    end: float
    text: str
    language: str | None = None
    metadata: dict[str, Any] | None = None

    @property
    def length(self) -> float:
        return self.end - self.start


@dataclass
class TextTextRecord:
    id: str
    source_text: str
    target_text: str
    source_language: str | None = None
    target_language: str | None = None
    metadata: dict[str, Any] | None = None


def write_jsonl(path: str, records: list[AudioTextRecord | TextTextRecord]) -> None:
    with open(path, "w", encoding="utf-8") as file:
        for record in records:
            file.write(json.dumps(asdict(record), ensure_ascii=False) + "\n")


def read_jsonl(path: str) -> Iterator[dict[str, Any]]:
    with open(path, encoding="utf-8") as file:
        for line_number, line in enumerate(file, start=1):
            if line.strip():
                try:
                    yield json.loads(line)
                except json.JSONDecodeError as error:
                    raise ValueError(f"{path}:{line_number}: 잘못된 JSON") from error