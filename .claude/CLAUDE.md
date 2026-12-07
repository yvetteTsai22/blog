# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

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

The build system auto-discovers any subdirectory of `_tool-recommends/` that has a `package.json`, skipping directories whose name starts with `_`. Starter templates live in `_tool-recommends/_templates/` (`product-1`, `product-2`) and are never deployed. Every product's `index.html` carries `<meta name="robots" content="noindex" />`; keep it. No changes to `build-tool-recommends.sh` or the GitHub Actions workflow are needed.

**Steps:**

1. **Create the product directory** by copying a template:
   ```bash
   cp -r _tool-recommends/_templates/product-1 _tool-recommends/<product-name>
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

- Base URL is `/blog` (all production paths are prefixed)
- Post permalinks: `/:title/`
- Post pagination separator: `--page-break--`
- Ruby 3.2, Node 18 (as used in CI)
