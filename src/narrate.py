"""
File: narrate.py
Author: AI Assistant
Created: 2026-12-30
Purpose: Turn an episode's script.json into voice.wav plus timeline.json.
         Each phrase is voiced separately, so caption timing follows real audio.
Usage: python narrate.py <episode_dir> <kokoro_model.onnx> <voices.bin>
"""
import json
import re
import sys
from pathlib import Path

import numpy as np
import soundfile as sf
from kokoro_onnx import Kokoro

MAX_CAPTION_WORDS = 4


def captions(text: str, start: float, duration: float,
             max_words: int = MAX_CAPTION_WORDS) -> list[dict]:
    """Split text into short captions, timed in proportion to their length."""
    if type(max_words) is not int or max_words < 1:
        raise ValueError(f"caption_words must be a whole number above 0, got {max_words!r}")
    chunks = []
    for phrase in re.split(r"(?<=[.?!,:])\s+", text):
        words = phrase.split()
        count = -(-len(words) // max_words)
        # Spread words evenly so no caption is left with a single stray word.
        edges = [round(i * len(words) / count) for i in range(count + 1)]
        chunks += [" ".join(words[i:j]) for i, j in zip(edges, edges[1:])]
    total, out = sum(len(c) + 2 for c in chunks), []
    for chunk in chunks:
        span = duration * (len(chunk) + 2) / total
        out.append({"text": chunk, "start": start, "end": start + span})
        start += span
    return out


def main(episode: Path, model: str, voices: str) -> None:
    script = json.loads((episode / "script.json").read_text())
    # Wide videos can set "caption_words" in script.json; Shorts leave it out.
    max_words = script.get("caption_words", MAX_CAPTION_WORDS)
    tts = Kokoro(model, voices)
    audio, lines, caps, clock, rate = [], [], [], 0.0, 24000
    for line in script["lines"]:
        shown = re.split(r"(?<=[.?!])\s+", line.get("show", line["say"]))
        spoken = re.split(r"(?<=[.?!])\s+", line["say"])
        if len(shown) != len(spoken):
            raise ValueError(f"'show' and 'say' need equal sentence counts: {line}")
        line_start, sentences = clock, []
        for say, show in zip(spoken, shown):
            samples, rate = tts.create(say, voice=script["voice"], speed=script["speed"], lang="en-us")
            samples = np.asarray(samples).squeeze()
            print(f"{clock:6.2f}s  {say}  /{tts.tokenizer.phonemize(say, 'en-us')}/")
            duration = len(samples) / rate
            sentences.append(clock)
            caps += captions(show, clock, duration, max_words)
            pause = np.zeros(int(script["gap"] * rate), dtype=samples.dtype)
            audio += [samples, pause]
            clock += duration + len(pause) / rate
        lines.append({"start": line_start, "end": clock, "sentences": sentences})
    audio.append(np.zeros(int(script["tail"] * rate), dtype=audio[0].dtype))
    clock += script["tail"]
    lines[-1]["end"] = clock
    sf.write(episode / "voice.wav", np.concatenate(audio), rate)
    (episode / "timeline.json").write_text(
        json.dumps({"duration": clock, "lines": lines, "captions": caps}, indent=1))
    print(f"total {clock:.1f}s")


if __name__ == "__main__":
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    main(Path(sys.argv[1]), sys.argv[2], sys.argv[3])
