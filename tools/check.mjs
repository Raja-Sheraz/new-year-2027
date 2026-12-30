// Opens the email at many widths, with and without its CSS, light and dark. Reports overflow, broken pictures, small text.
import { createRequire } from 'module'; import path from 'path'; import fs from 'fs'; import { fileURLToPath, pathToFileURL } from 'url'
const root = path.join(path.dirname(fileURLToPath(import.meta.url)), '..'), url = pathToFileURL(root + '/index.html').href
const p = createRequire(process.env.QA || '/Users/rsk/RSK/Iplex project/.qa-tools/x.js')('puppeteer-core')
const b = await p.launch({ executablePath: '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome' })
const one = async (w, mode) => { const g = await b.newPage(); await g.setViewport({ width: w, height: 800, deviceScaleFactor: 1, isMobile: w < 700, hasTouch: w < 700 }); await g.goto(url, { waitUntil: 'load' })
  await g.evaluate(m => { if (m === 'nocss') document.querySelectorAll('style').forEach(s => s.remove())
    if (m === 'dark') { document.body.style.background = '#121212'; document.querySelectorAll('table,td,div,p,a,span').forEach(e => { const s = getComputedStyle(e), c = s.color.match(/\d+/g).map(Number); if (e.style.background) e.style.background = '#121212'; if (e.style.color) { const l = (c[0] * 2 + c[1] * 5 + c[2]) / 8; if (l < 130) e.style.color = c[0] > 200 ? '#ff7ab4' : '#b9d6f2' } }) } }, mode)
  const r = await g.evaluate(() => { const vis = e => e.offsetParent && e.getClientRects().length
    return { over: document.documentElement.scrollWidth - innerWidth, broken: [...document.images].filter(i => !i.naturalWidth).length, h: document.documentElement.scrollHeight,
      small: [...document.querySelectorAll('p')].filter(vis).filter(e => parseFloat(getComputedStyle(e).fontSize) < 14).length, img: [...document.images].filter(vis).filter(i => i.getBoundingClientRect().right > innerWidth + 1).length } })
  await g.screenshot({ path: `${root}/exports/shots/${mode}-${w}.png`, fullPage: true }); await g.close(); return `${mode} ${w}: ${JSON.stringify(r)}` }
const jobs = [[320, 'light'], [360, 'light'], [375, 'light'], [414, 'light'], [540, 'light'], [599, 'light'], [600, 'light'], [673, 'light'], [744, 'light'], [768, 'light'], [820, 'light'], [844, 'light'], [1024, 'light'], [1280, 'light'], [1920, 'light'], [375, 'nocss'], [1280, 'nocss'], [375, 'dark'], [1280, 'dark']]
for (let i = 0; i < jobs.length; i += 4) console.log((await Promise.all(jobs.slice(i, i + 4).map(j => one(...j)))).join('\n'))
await b.close()
