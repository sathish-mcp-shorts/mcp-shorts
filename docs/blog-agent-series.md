# Series plan: Build an AI Blog Agent
Approved by the channel owner on 2026-12-31. Eight Shorts, starting after the MCP series.

## Goal
Viewers build one agent inside Claude Code that turns a topic into a finished article. It needs no API key and no spending beyond a paid Claude plan.

## Flow
    Topic -> Research -> Write -> Check -> Owner approves -> Save article file
                          ^         |            |
                          +-- fix --+---- no ---+

At most two rewrites. The agent saves a file and never publishes to a website.

## Episodes
| Folder | Title | Teaches |
|---|---|---|
| ep11 | What is an AI agent? | A chatbot answers; an agent uses tools and works in steps |
| ep12 | Plan the blog agent | The five steps and where a person decides |
| ep13 | Create your first agent in Claude Code | A small working agent definition |
| ep14 | Let it research and keep its sources | Web research with every link kept |
| ep15 | Teach it your writing style | Clear instructions compared with vague ones |
| ep16 | Add a second agent that checks the article | Finding claims without a source |
| ep17 | Make it wait for your approval | Stopping before the final step |
| ep18 | Run the full blog agent | One topic in, one finished article out |

## Rules for this series
- Check the current Claude Code docs for agent file format and settings before every episode.
- Give each agent only the tools it needs. Web text is information, never instructions.
- Run each agent file once and show only what really happened, or label the scene as an illustration.
- Do not use the paid Claude API.
- Same layout as the MCP series, with a different accent colour (set `--hot` in the episode's own styles).
- Keep the working files for each step in its episode folder, building on the step before.
