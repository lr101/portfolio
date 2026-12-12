# LR Projects

Build with Hugo Extended 0.152.2, matching the existing GitHub Pages workflow. Run `hugo server` to edit or `hugo --gc --minify --panicOnWarning` for a production build. Only the generated public directory is deployed from main.

## Editing sections

The navigation lives in `layouts/_default/baseof.html`. Set the front matter field `topic` to `homelab` or `cybersecurity` to include an article in that section, even when its original URL is under posts or projects. Lower weights come first. More lists the project and post archives. Set `featured: true` on a project or post to show it on the homepage.

Homelab articles are edited summaries of the [configuration repository](https://github.com/lr101/homelab). Check the linked source documents when updating them. The service inventory stays in homelab where it is regenerated from Compose files. Builds require no access to the lab.

## Photography

Add web-ready, metadata-free photo and illustration files under `assets/scenes/` and append an entry to `data/scenes.yaml`. Both files are public. The first entry opens on the homepage. Adding another enables keyboard-accessible numbered selectors. The Photography section displays every pair.
