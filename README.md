# LR Projects

Build with Hugo Extended 0.152.2, matching the existing GitHub Pages workflow. Run `hugo server` to edit or `hugo --gc --minify --panicOnWarning` for a production build. Only the generated public directory is deployed from main.

## Editing sections

The navigation lives in `layouts/_default/baseof.html`. Set the front matter field `topic` to `homelab` or `more` to include an article in that section, even when its original URL is under posts or projects. Lower weights come first. More lists the project and post archives. Set `featured: true` on a project or post to show it on the homepage.

Homelab articles are edited summaries of the [configuration repository](https://github.com/lr101/homelab). Check the linked source documents when updating them. The service inventory stays in homelab where it is regenerated from Compose files. Builds require no access to the lab.

## Photography

Add web-ready, metadata-free photo and illustration files under `assets/scenes/` and append an entry to `data/scenes.yaml`. Both files are public. The first entry opens on the homepage. Adding another enables keyboard-accessible numbered selectors. The Photography section displays every pair.

## Homelab articles and Insights

Edit the short Markdown pages in `content/homelab/` and `content/projects/2-homelab.md`. The machines page keeps its original URL.

To update the public snapshot, open the desired date range in T3 Code in Berlin time. Run `python3 scripts/usage.py` locally and inspect `git diff data/usage.json`. The exporter reads the most recently viewed summary. It publishes only model labels, dates and weekly counts. Never commit the cache itself. The build uses the checked-in JSON. No account access is needed in CI.

The calendar chart covers the year of the latest snapshot. Before the selected T3 range the exporter reads local Codex usage events only. Use the widest available T3 range to include all providers. Check coverage dates before publishing. New models require a reviewed name in the exporter and a color in the usage template.

## Writing and testing

Follow the [editorial and graphics guide](EDITORIAL.md). Each homelab article uses `topic: homelab` and a `series` of Build, Operate or Machines. Copy an existing profile for the machine fields. The address book reads the front matter directly.

Run `hugo --cleanDestinationDir --minify --panicOnWarning`. To test the generated pages locally, install playwright-core with `npm install --no-save --package-lock=false playwright-core` and run `CHROMIUM_PATH=/path/to/chromium node scripts/layout.mjs`. These tools are only for testing.
