# AGENTS.md

This file provides guidance to Codex (claude.ai/code) when working with code in this repository.

## Project Overview

Hybrid blog system: **Jekyll** (main blog) + **React/Vite** apps (affiliate landing pages under `_tool-recommends/`). Theme is Jekflix (Netflix-inspired). Deployed to GitHub Pages at `https://yvettetsai22.github.io/blog/`.

## Build & Dev Commands

### Jekyll Blog
- `gulp` — Dev server with BrowserSync, file watching, and live reload
- `gulp build` — Production build (theme + SASS + JS + images + Jekyll)
- `bundle exec jekyll build --baseurl '/blog'` — Jekyll-only build with production base URL
- `bundle exec jekyll serve --baseurl '/blog'` — Jekyll-only local server

### Tool-Recommend Landing Pages
- `./build-tool-recommends.sh` — Build all affiliate products and copy to `_site/tool-recommend/`
- `cd _tool-recommends/product-N && npm run dev` — Vite dev server for individual product
- `cd _tool-recommends/product-N && npm run build` — Production build for individual product
- Use `npm install --legacy-peer-deps` to handle dependency conflicts in tool-recommend apps

### Full Dev Environment
- `bash ./dev.sh` — Starts Jekyll server + tool-recommend auto-sync together

### Scaffolding
- `./initpost.sh -c My New Post Title` — Create a new blog post in `_posts/`

## Architecture

### Build Pipeline (Gulp)
The Jekyll config is **generated**, not hand-edited. Gulp assembles `_config.yml` from partials in `src/yml/` (site.yml, theme.yml, social.yml, posts.yml, advanced.yml). Theme colors in `src/yml/theme.yml` are converted through a YAML → JSON → SCSS pipeline to produce `_sass/_theme.scss`. JavaScript in `src/js/main/` is concatenated and minified to `assets/js/scripts.min.js`.

**Do not edit `_config.yml` directly** — edit the source files in `src/yml/` instead.

### Two Independent Build Systems
1. **Jekyll** (Ruby/Gulp): Blog posts, layouts, SASS → `_site/`
2. **Vite+React** (Node/TypeScript): Each product in `_tool-recommends/product-N/` is a standalone React app with its own `package.json` and `vite.config.ts`

The affiliate pages are built *after* Jekyll (since Jekyll clears `_site/`) and copied into `_site/tool-recommend/`. Jekyll's `keep_files` config preserves the `tool-recommend/` directory across rebuilds.

### Tool-Recommend Pattern
- All product content lives in `src/config.ts` — no component editing needed for content changes
- Shared UI components live in `_tool-recommends/shared/components/` as a reference; they are **copied** into each product's `src/components/` for build isolation
- Each product's `vite.config.ts` sets a unique base path: `/blog/tool-recommend/<product-name>/`

### Adding a New Product Landing Page

The build system auto-discovers any subdirectory of `_tool-recommends/` that has a `package.json`. No changes to `build-tool-recommends.sh` or the GitHub Actions workflow are needed.

**Steps:**

1. **Create the product directory** by copying an existing one as a template:
   ```bash
   cp -r _tool-recommends/instadoodle _tool-recommends/<product-name>
   cd _tool-recommends/<product-name>
   npm install --legacy-peer-deps
   ```

2. **Update `vite.config.ts`** — change the `base` path:
   ```ts
   base: '/blog/tool-recommend/<product-name>/',
   ```

3. **Edit `src/config.ts`** — all product content (title, description, affiliate URL, features, FAQ, etc.) lives here. No component editing needed.

4. **Test locally:**
   ```bash
   npm run dev
   # visit http://localhost:3002/blog/tool-recommend/<product-name>/
   ```

5. **Commit and push** — CI will auto-build and deploy to:
   ```
   https://yvettetsai22.github.io/blog/tool-recommend/<product-name>/
   ```

### Content Structure
- Blog posts: `_posts/YYYY-MM-DD-title.md` with YAML front matter
- Authors: `_authors/` (Jekyll collection)
- Categories: `category/` (NLP, blog, code, css, diet, life, music, tips, tool, travel, tutorial, work)
- Layouts: `_layouts/` (Liquid templates: home, post, page, contact)
- Theme SCSS: `_sass/`

## CI/CD

GitHub Actions (`.github/workflows/build-tool-recommends.yml`):
1. Builds Jekyll with `--baseurl '/blog'`
2. Builds each tool-recommend product (`npm install --legacy-peer-deps && npm run build`)
3. Copies built products into `_site/tool-recommend/`
4. Deploys `_site/` to GitHub Pages via `peaceiris/actions-gh-pages@v3`

## Key Conventions

- **Conversation language:** The user's Mandarin is Taiwanese or Mainland Mandarin. Reply in Mandarin (use Traditional Chinese by default); do not reply in Cantonese.
- Base URL is `/blog` (all production paths are prefixed)
- Post permalinks: `/:title/`
- Post pagination separator: `--page-break--`
- Ruby 3.2, Node 18 (as used in CI)

## External Integrations and MCP Access

- Before saying an external service is unavailable, check the tools exposed in the current session and the Codex CLI's active MCP tools. In the interactive Codex CLI, use `/mcp` or `/mcp verbose`; use `codex mcp list` and, when relevant, `codex mcp get <name>` only when a shell command is available or the user asks about saved CLI configuration. Do not infer CLI MCP availability from the current session's tool list alone.
- Treat ChatGPT Apps/plugin installation, Codex CLI MCP configuration, and application-specific integrations (such as the blog pipeline's Notion REST client) as separate access paths. State which path is configured and which path is actually available to the current session.
- Use the service route specified by the task or its workflow. Do not substitute a pipeline REST client for a requested MCP workflow just because the pipeline has credentials. If the CLI has an MCP server configured but its tools are not exposed in this session, report that mismatch accurately instead of claiming the service is inaccessible.
- Before writing to an external service, verify the intended account/workspace and use the authorized route for that workflow. Never ask the user to paste credentials into chat.

<!-- gitnexus:start -->
# GitNexus — Code Intelligence

This project is indexed by GitNexus as **blog** (4000 symbols, 8346 relationships, 244 execution flows).

> Index stale? Run `node .gitnexus/run.cjs analyze --index-only` from the project root — it auto-selects an available runner. No `.gitnexus/run.cjs` yet? Bootstrap with `npx`, `bunx`, or `pnpm dlx` — e.g. `bunx gitnexus@latest analyze` (npm 11 npx crash; #1939).

## Always Do

- **MUST run impact before editing.** Use `impact({target: "symbolName", direction: "upstream"})` or `node .gitnexus/run.cjs impact "symbolName" --direction upstream --repo .`; report callers, processes, and risk. Never substitute grep for graph analysis.
- **MUST analyze graph changes before committing.** Use `detect_changes({scope: "all"})` (MCP) or `node .gitnexus/run.cjs detect-changes --scope all --repo .` (CLI fallback). `partial: true` or `truncated: true` is not a clean check — a zero means unseen, not unaffected; re-run it. For regression review: `detect_changes({scope: "compare", base_ref: "master"})` or `node .gitnexus/run.cjs detect-changes --scope compare --base-ref "master" --repo .`.
- MUST warn on HIGH/CRITICAL `risk` pre-edit; never use `riskSharedAxes` to waive a HIGH/CRITICAL `risk` warning. Compare File/symbol: MCP File omits axes; Graph-RAG expands File.
- **MUST treat `risk: UNKNOWN` as unresolved, not as low.** An empty caller set is not evidence the symbol is unused — it can also mean the callers are not resolvable by the index (plain-object property access, dynamic dispatch, cross-language calls). `impact` pairs `UNKNOWN` with a `riskNote` saying so. Confirm with a text search before treating the symbol as safe to change or delete; do not proceed on the strength of a zero.
- **MUST use `query({search_query: "concept"})` for concepts/flows, `context({name: "symbolName"})` for a named symbol, or `impact` for blast radius, on read-only callers, dependencies, imports, or execution flow.** Graph first; text search only for empty/`UNKNOWN`/literals.
- For security review, `explain({target: "fileOrSymbol"})` lists taint findings (source→sink flows; needs `analyze --pdg`).

## Never Do

- NEVER edit a function, class, or method before MCP/CLI impact analysis.
- NEVER ignore HIGH or CRITICAL risk warnings from impact analysis, and never read `UNKNOWN` as an all-clear — it means the walk could not answer, which is the one verdict that requires confirming by other means.
- NEVER rename symbols with find-and-replace — use `rename` which understands the call graph.
- NEVER commit before MCP/CLI graph change analysis.

## Resources

| Resource | Use for |
| --- | --- |
| `gitnexus://repo/blog/context` | Codebase overview, check index freshness |
| `gitnexus://repo/blog/clusters` | All functional areas |
| `gitnexus://repo/blog/processes` | All execution flows |
| `gitnexus://repo/blog/process/{name}` | Step-by-step execution trace |

## CLI

| Task | Read this skill file |
| --- | --- |
| Understand architecture / "How does X work?" | `.claude/skills/gitnexus-exploring/SKILL.md` |
| Blast radius / "What breaks if I change X?" | `.claude/skills/gitnexus-impact-analysis/SKILL.md` |
| Trace bugs / "Why is X failing?" | `.claude/skills/gitnexus-debugging/SKILL.md` |
| Rename / extract / split / refactor | `.claude/skills/gitnexus-refactoring/SKILL.md` |
| Tools, resources, schema reference | `.claude/skills/gitnexus-guide/SKILL.md` |
| Index, status, clean, wiki CLI commands | `.claude/skills/gitnexus-cli/SKILL.md` |

<!-- gitnexus:end -->
