# Free Homoleen Tool Connections

Last reviewed: 2026-12-13

The goal is free accounts, no payment card, no API-key creation, no terminal commands, and no setup longer than about 30 seconds after opening the connection page. A service may still impose free-tier usage limits.

## Connect these first

| Priority | Tool | Connection | Free/no-card position | Homoleen use |
|---|---|---|---|---|
| 1 | Netlify | [Open Netlify MCP](https://mcp.netlify.com/mcp) | Hosted remote MCP with account authorization. Netlify has a Free plan; deploy/build usage is limited by that plan. | Inspect sites and deploys, trigger previews and deployments, review deploy status. |
| 2 | Figma | [Open Figma MCP](https://mcp.figma.com/mcp) | Remote OAuth. Figma Starter supports MCP access; advanced write-to-design workflows require eligible paid seats/plans. | Read design files, inspect components and variables, capture design context before rebuilding screens. |
| 3 | Supabase | [Open Supabase MCP](https://mcp.supabase.com/mcp) | Hosted OAuth; Supabase has a Free plan. Use the existing project and start read-only. | Inspect schema, database, auth and storage configuration. Do not enable destructive tools by default. |
| 4 | GitHub | [GitHub MCP endpoint](https://api.githubcopilot.com/mcp/) | Available to GitHub users regardless of plan; OAuth can be used without a personal access token. | Repositories, branches, commits, issues, pull requests and code. Already connected in this ChatGPT workspace. |

### 30-second authorization flow

For a supported MCP client:
1. Add the service's remote MCP URL.
2. Choose Connect / Sign in.
3. Approve only the requested account and scopes.
4. Return to the client and verify the connection.

No API keys or personal access tokens should be created for these remote OAuth connections. The client must support remote Streamable HTTP MCP and OAuth.

## Free asset and design sources (no authorization)

These are especially useful for Homoleen's world art. They are not MCP servers, but can be used directly without API keys.

| Source | Best use | Access |
|---|---|---|
| [Poly Haven](https://polyhaven.com/) | HDRIs, PBR materials, textures and 3D assets | Free public asset library and API. Check each asset's license metadata before bundling. |
| [ambientCG](https://ambientcg.com/) | PBR materials, ground, walls, stone, wood, terrain textures | Free public asset library. Preserve asset/license attribution metadata. |
| [Kenney](https://kenney.nl/assets) | Low-poly and stylized game assets, props, UI and environment kits | Free public asset packs; check the license included with each pack. |
| [Google Fonts](https://fonts.google.com/) | Readable, consistent typography for the campus and parent dashboard | Free font library. Review each font's license. |
| [Three.js](https://threejs.org/) | Browser-based 3D rendering and interaction | Free open-source library; no account or key. |
| [Blender](https://www.blender.org/) | Modeling, materials, rigging, animation and asset optimization | Free open-source desktop software; no account or key. |

## Do not spend time connecting these yet

- Meshy: hosted 3D generation may require credits or paid API access. Not part of the no-card baseline.
- ComfyUI: free software, but a reliable hosted GPU workflow needs compute and setup. Keep as a later local/self-hosted option.
- PlayCanvas: useful engine/editor, but confirm current free-plan collaboration and hosting limits before depending on it.
- A second database provider: don't add Neon just because it has an MCP. Homoleen already has Supabase in its integration plan; avoid splitting data across databases.

## Safety defaults

- Never put API keys, access tokens, .env contents, student data or private family records in this public repository.
- Start database connections read-only. Ask before writes, schema changes, deployments, environment-variable changes or deleting resources.
- Use a development branch and preview deployment before production.
- Limit each agent to the one repository/site/project it needs.
- Do not grant access to children's personal data for design, asset, or documentation tools.
- A free plan does not mean unlimited use or a guarantee that a vendor will never change its pricing.

## Current connection checks

- GitHub: connected and working in this ChatGPT workspace.
- Netlify: OAuth is connected and a Free team is visible, but that team returns zero sites. The newcademy.netlify.app deployment is not visible in the connected team. The remaining action is to grant this Netlify connection access to the team that owns that site, or confirm the correct Netlify account.
- Figma: connected on a Starter View seat. Read/inspect workflows are available; some design-write workflows require a paid seat.
- Supabase: connected and three projects are visible. The existing unify-academy project is currently marked INACTIVE. Do not create a duplicate database or resume/modify it without checking whether it is the intended Homoleen backend.

## Official setup references

- [Netlify MCP setup](https://docs.netlify.com/build/build-with-ai/agent-setup-guides/agent-setup-overview/)
- [Figma MCP setup](https://help.figma.com/hc/en-us/articles/32132100833559-Get-started-with-the-Figma-MCP-server)
- [Supabase MCP server](https://supabase.com/docs/guides/ai-tools/mcp)
- [GitHub MCP setup](https://docs.github.com/en/copilot/how-tos/copilot-in-your-ide/customize-copilot/extend-copilot-with-tools-and-context/set-up-the-github-mcp-server)
