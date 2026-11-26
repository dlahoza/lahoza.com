# lahoza.com

Personal blog. Hugo + PaperMod, hosted on Cloudflare Pages, comments via Giscus.

## Local development

```bash
brew install hugo                 # needs Hugo >= 0.158
git submodule update --init       # fetch the theme
hugo server -D                    # http://localhost:1313 (includes drafts)
```

## New post

```bash
hugo new content posts/my-post.md   # set draft: false when ready, then push
```

## Cloudflare Pages build settings

- Framework preset: Hugo
- Build command: `hugo --gc --minify`
- Output directory: `public`
- Environment variable: `HUGO_VERSION` = `0.158.0` (or newer)
