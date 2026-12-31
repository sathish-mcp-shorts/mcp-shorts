# Producing the next episode
1. Read `context.md` and `PUBLISHING_RULES.md`. The next episode is the first planned one with no folder in `episodes/`. If none remain, stop and ask the owner for topics.
2. If the previous episode's pull request is still open, build on its branch so no work is repeated or lost.
3. Check the current official docs for the topic: the MCP docs and SDK version for episodes 1 to 10, and the Claude Code docs plus `docs/blog-agent-series.md` for episodes 11 to 18. Older tutorials use outdated APIs.
4. Write the on-screen code and its test (`test_*.py`) first. Concept episodes without code need no test. Then write `script.json` (45 to 58 seconds), `scenes.html` and `metadata.md`, using ep01 as the format reference but with visuals made for the new topic.
5. Run `scripts/setup.sh`, then `scripts/build.sh epNN`.
6. Look at still frames from every scene: no overlaps, clipped text or leftover single-word captions. Duration must be under 60 seconds.
7. Check every item in `PUBLISHING_RULES.md`. If anything fails or is uncertain, stop and report it instead of uploading.
8. Commit, push and open a pull request.
9. Check that no post for this episode is already scheduled or published, then schedule it in Metricool as a private YouTube Short, not made for kids, about 10 minutes ahead. Use the video's raw GitHub address with the full commit ID.
10. Confirm the status is Published, then give the owner the link and ask them to watch it with sound. Never make a video public.
