# Long video plan: Build an MCP Server for Claude, Full Beginner Guide
Outline approved by the channel owner on 2026-12-31. The full script needs the owner's approval before anything is built.

- Format: 1920x1080, about 11 minutes, about 1,500 spoken words, in `long/mcp-guide/`
- Story: one helper for an invented online shop, starting from the Episode 1 order tool and growing in each part
- Newly made, not the Shorts joined together

## Parts
| # | Start | Teaches | On screen |
|---|---|---|---|
| 1 | 0:00 | The finished result | Claude finds order 1042: "Shipped" |
| 2 | 0:30 | What MCP is | Diagram built piece by piece |
| 3 | 1:30 | First server: name, tool, description, run | The code, a few lines at a time |
| 4 | 3:30 | Connect to Claude Desktop, common mistakes | Setup steps |
| 5 | 4:30 | Tools, resources and prompts | One shop example of each |
| 6 | 5:45 | Returns policy file, read-only database, delivery API | The helper growing |
| 7 | 8:15 | Test the server first | MCP Inspector finding a real bug |
| 8 | 9:15 | Too much access, secrets in code, trusting outside text; local or remote | Wrong way beside right way |
| 9 | 10:45 | Recap and the blog agent series | The finished helper |

## Rules
- `PUBLISHING_RULES.md` applies. All shop data and the delivery API are invented.
- Check the current official docs, and test all code before it is shown.
- Label drawn Claude Desktop screens as illustrations unless the owner supplies recordings.
- The result comes first, each part ends with something that works, and the screen changes every 4 to 6 seconds.
- Add YouTube chapters to the description. Upload as private.
- Build with `scripts/build.sh long/mcp-guide`. Copy the wide setup from `long/sample/` (see `README.md`), and keep scene content above 860px so it clears the captions.
- GitHub refuses files over 100 MB: check the video size before committing.

## Dates
| Date | Step |
|---|---|
| 23 to 24 January 2027 | Send the full script to the owner, updated with what the Shorts' numbers show |
| By 27 January | Owner approves the script and records their voice, or chooses the AI voice |
| 28 January | Build and upload as private, only if the script is approved |
