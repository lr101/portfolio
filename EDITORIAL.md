# Writing and graphics for LR Projects

## Give each post a purpose

Use short topic names for titles, such as “WireGuard”, “Docker Compose” or “Medion”. Put the story or question in the summary.

Start with something I tried, a decision I made or a failure I can document. Explain the effect on someone using the service. Put background after the first useful answer. Use first person for experience and direct instructions for repeatable steps. Keep one action per step. Explain unfamiliar terms where they first matter.

- **Build posts** identify the host, prerequisites and working directory. Show a small working example, the expected result and the first check if it fails.
- **Operations posts** start with a symptom. Separate observation, diagnosis and change. Mention downtime, data loss and rollback before any risky step. Restore into an empty directory first.
- **Machine posts** explain why this workload lives here. Record the private address, access hostname, verified system details and an operating constraint. Distinguish hardware capacity from container limits. Link the relevant Compose directory. Never guess a model number.
- **Lessons learned** describe what failed, what changed and how to tell if it worked. Distinguish a proposed improvement from something already deployed.

Use backticks for commands, paths and field names. Keep credentials, client profiles, session IDs and private keys out of examples. Check configuration claims against the linked revision before publishing. See [Google’s guide to procedures](https://developers.google.com/style/procedures).

## Draw one idea at a time

Write the question the graphic answers first. If a sentence answers it more clearly, use the sentence.

- Show a request as an ordered path. Label each hop with the action it performs. Keep backups off a diagram of live traffic. Use HTML for labels so the layout can reflow and a screen reader can follow the same order.
- Use the site’s dark green for structure, rust for actions and neutral backgrounds. Reserve extra colors for data. Use labels, patterns or tables alongside colors. Keep data colors consistent across updates.
- For charts, state the unit, period, timezone, grouping and missing data. Start bars at zero. Put dates on the horizontal axis and provide exact values without hover. Keep narrow screens readable without shrinking the page.
- Keep the original framing and recognizable landmarks in photo illustrations. Label generated artwork, provide an original for comparison and remove location metadata before export.

## Review a release

Build into a clean directory. Test 320, 360, 390, 768, 1024 and 1440 CSS pixels with details expanded. Check keyboard navigation, long names, chart labels and a large text setting. Tables and code may scroll inside their own boxes. Never hide overflow on the page to pass a test.

Review the published HTML and its fingerprinted CSS together. A style change must produce a new URL. After deployment, open a page visited before the release and verify the chart and navigation without clearing the browser cache.
