// Run from the repository root after a clean Hugo build.
import { chromium } from "playwright-core"
import { readdirSync } from 'node:fs'
import assert from 'node:assert/strict'

const browser = await chromium.launch({executablePath: process.env.CHROMIUM_PATH})
try {
  const page = await browser.newPage({ isMobile: true })
  await page.route('**/*', route => {
    const url = new URL(route.request().url())
    if (url.origin !== 'https://lr-projects.de') return route.abort()
    return route.fulfill({ path: 'public' + url.pathname + (url.pathname.endsWith('/') ? 'index.html' : '') })
  })
  const paths = readdirSync('public', { recursive: true }).filter(p => p.endsWith('index.html'))
  assert(paths.includes('insights/index.html'))
  for (const path of paths) {
    await page.goto('https://lr-projects.de/' + path)
    await page.locator("main").waitFor() // Hugo aliases redirect before rendering content.
    await page.evaluate(async () => {
      document.querySelectorAll('details').forEach(el => { el.open = true })
      await document.fonts.ready
    })
    for (const width of [320, 360, 390, 768, 1024, 1440]) {
      await page.setViewportSize({ width, height: 800 })
      const fits = await page.evaluate(width => {
        const plot = document.querySelector('.plot')
        return document.documentElement.scrollWidth <= width &&
          [...document.querySelectorAll('.column')].every(el => {
            const bar = el.getBoundingClientRect()
            const box = plot.getBoundingClientRect()
            return bar.left >= box.left - 1 && bar.right <= box.right + 1
          })
      }, width)
      assert(fits, path + ' overflows at ' + width + 'px')
    }
  }
  console.log('Checked', paths.length, 'pages at six widths')
} finally {
  await browser.close()
}
