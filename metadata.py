from tinytag import TinyTag
from dataclasses import dataclass

@dataclass
class AudioMetadata:
    file_path: str
    title: str
    length: float   # seconds
    bitrate: float

def load(path: str) -> AudioMetadata:
    tag = TinyTag.get(path)
    return AudioMetadata(
        file_path=path,
        title=tag.title or path,
        length=tag.duration or 0.0,
        bitrate=tag.bitrate or 0.0
    )
