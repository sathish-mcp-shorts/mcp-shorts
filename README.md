# MCP Shorts
Vertical YouTube Shorts about building MCP servers for Claude, with the tested code from each episode.
Independent educational project, not affiliated with Anthropic.

- `episodes/epNN/`: narration (`script.json`), visuals (`scenes.html`), on-screen code with its test, upload text (`metadata.md`) and the finished video.
- `long/NAME/`: wide 1920x1080 videos, in the same format. `long/sample/` is a short working example.
- `business/dayNN/`: Shorts about small business ideas in India, in the same format.
- `src/`: narration, animation and rendering shared by all episodes.
- `PUBLISHING_RULES.md`: checks every episode must pass. `AUTOMATION.md`: steps for producing the next one.

## Build an episode
Needs Python 3.10+, Node with Playwright, ffmpeg, and the Inter and JetBrains Mono fonts.

    scripts/setup.sh
    scripts/build.sh ep01
    scripts/build.sh long/sample

Preview single frames with `node src/render.cjs episodes/ep01 stills 5 20 40`.

## Make a wide video
Copy the first lines of `long/sample/scenes.html`: `data-format="wide"` on the `<html>` tag, and `wide.css` after `theme.css`. Set `"caption_words": 8` in `script.json` for longer captions. Without these, a video is tall with 4-word captions.

## Test the tools

    node --test tests/render.test.cjs
    .venv/bin/python tests/test_narrate.py
