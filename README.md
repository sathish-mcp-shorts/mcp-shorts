# MCP Shorts
Vertical YouTube Shorts about building MCP servers for Claude, with the tested code from each episode.
Independent educational project, not affiliated with Anthropic.

- `episodes/epNN/`: narration (`script.json`), visuals (`scenes.html`), on-screen code with its test, upload text (`metadata.md`) and the finished video.
- `src/`: narration, animation and rendering shared by all episodes.
- `PUBLISHING_RULES.md`: checks every episode must pass. `AUTOMATION.md`: steps for producing the next one.

## Build an episode
Needs Python 3.10+, Node with Playwright, ffmpeg, and the Inter and JetBrains Mono fonts.

    scripts/setup.sh
    scripts/build.sh ep01

Preview single frames with `node src/render.cjs episodes/ep01 stills 5 20 40`.
