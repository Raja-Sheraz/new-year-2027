// Draws the whole email as two boards (desktop 670px, phone 400px) with the real fonts and cuts them into rows.
// Confetti and photo come from the designer's 4x exports. Text is drawn again: Figma's 23px on 1280 would be 12px in an email.
// Run: node tools/art.mjs d & node tools/art.mjs m & wait (one browser each, two pages in one browser block each other). A changed picture needs a new V, inboxes keep the old file.
import { createRequire } from 'module'; import path from 'path'; import fs from 'fs'; import { fileURLToPath } from 'url'
const root = path.join(path.dirname(fileURLToPath(import.meta.url)), '..'), X = 'file://' + encodeURI(root) + '/exports/'
const puppeteer = createRequire(process.env.QA || '/Users/rsk/RSK/Iplex project/.qa-tools/x.js')('puppeteer-core')
const VER = { d: 'v2', m: 'v2' } // the same in build.py
const NAVY = '#003D6F', PINK = '#FF2E93', GREY = '#475569', pk = t => `<span style="color:${PINK}">${t}</span>`
// k = scale of the board against Figma. blank = Figma areas with text, logo or photo: only the confetti is kept
const D = { w: 670, dpr: 2, src: 'desktop-4x.png', FW: 1280, FH: 1708, cut: 780, photo: [100, 543, 1080, 469], r: 24, logo: [526, 60, 228, 77],
  blank: [[526, 60, 228, 77], [214, 185, 860, 145], [205, 333, 875, 185], [96, 539, 1088, 477], [330, 1055, 625, 150], [190, 1216, 900, 200], [436, 1425, 408, 74], [276, 1515, 735, 80], [500, 1575, 280, 90]] }
const M = { w: 400, dpr: 3, src: 'mobile-4x.png', FW: 400, FH: 1317, cut: 610, photo: [36, 502, 328, 205], r: 24, logo: [148, 52, 105, 32],
  blank: [[148, 52, 105, 32], [62, 125, 212, 60], [62, 195, 276, 62], [40, 278, 322, 208], [33, 499, 334, 211], [58, 726, 284, 128], [38, 868, 325, 192], [60, 1078, 280, 60], [36, 1160, 328, 31], [128, 1190, 160, 26], [120, 1216, 160, 72], [378, 876, 20, 18]] }
const crop = (c, [x, y, w, h], W, extra = '') => { const s = W / w; return `<div style="width:${W}px;height:${h * s}px;margin:0 auto;background:url(${X}${c.src}) ${-x * s}px ${-y * s}px/${c.FW * s}px auto;${extra}"></div>` }
const arrow = `<svg viewBox="0 0 24 14" style="height:.42em;margin-left:.3em;vertical-align:.09em" fill="none" stroke="#fff" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M1 7h21M17 2l5 5-5 5"/></svg>`
// Figma shows the ! of another font, the brand font's own is much thinner
const bang = `<svg viewBox="0 0 28 162" style="height:.75em;margin-left:.12em;vertical-align:-.015em" fill="${PINK}"><path d="M1 0h26l-6 114H8z"/><circle cx="14" cy="147" r="14"/></svg>`
const css = `*{box-sizing:border-box;margin:0}body{background:#fff}@font-face{font-family:f56;src:url(${X}f56-full.otf)}
.b{position:relative;background:#fff;text-align:center;overflow:hidden;font-family:Poppins;color:${GREY}}.s{position:relative;overflow:hidden}.h{font-family:f56;color:${NAVY}}.n{color:${NAVY}}
.c{position:absolute;left:0;right:0}.btn{display:inline-block;background:${PINK};color:#fff;font:700 20px/1 'Barlow Condensed';border-radius:60px}`
const conf = (c, id) => { const k = c.w / c.FW, top = c.cut * k, bot = (c.FH - c.cut) * k
  const g = (y0, h, pos) => `<div class="c" style="${pos}:0;height:${h}px;overflow:hidden"><div style="position:absolute;left:0;top:${-y0 * k}px;width:${c.w}px;height:${c.FH * k}px;background:url(${X}${c.src}) 0 0/100% 100%">${c.blank.map(([x, y, w, h]) => `<i style="position:absolute;background:#fff;left:${x * k}px;top:${y * k}px;width:${w * k}px;height:${h * k}px"></i>`).join('')}</div></div>`
  return g(0, top, 'top') + g(c.cut, bot, 'bottom') }
const board = (id, c, rows) => `<div class="b" id="${id}" style="width:${c.w}px">${conf(c)}${Object.entries(rows).map(([n, [h, t]]) => `<div class="s" data-n="${n}" style="height:${h}px">${t}</div>`).join('')}</div>`
const p = (fs, lh, w, t, st = '') => `<div style="font-size:${fs}px;line-height:${lh}px;max-width:${w}px;margin:0 auto;text-wrap:balance;${st}">${t}</div>`
const T = { l: 'Here\'s to another year of discovering the world together.', a: 'As we welcome 2027, we want to thank you for being part of the TRVLER.co community. Every destination has a story, every journey creates a memory, and we\'re excited to share many more with you in the year ahead.',
  f: 'From fireworks lighting up Sydney Harbour to Madrid\'s midnight grape tradition, Dubai\'s spectacular Burj Khalifa celebrations and Rio\'s unforgettable beach parties, the world welcomes the New Year in extraordinary ways.',
  q: 'Where would you love to celebrate?', c: 'Wherever 2027 takes you, we\'re glad to be part of your journey.', s: 'With love,<br>Team TRVLER.co' }
// phone text is larger than Figma's 15px: Gmail's app keeps 16dp free on both sides, a 360dp phone shows the 400px board at 312dp
// desktop paragraphs break exactly where the design breaks them (3 lines)
const br = (t, ...ends) => ends.reduce((s, e) => s.replace(e + ' ', e + '<br>'), t)
const html = `<link href="https://fonts.googleapis.com/css2?family=Poppins:wght@400;700&family=Barlow+Condensed:wght@700&display=block" rel="stylesheet"><style>${css}</style>` +
  board('d', D, {
    logo: [78, `<div style="padding-top:31px">${crop(D, D.logo, 120)}</div>`],
    intro: [218, `<div class="h" style="font-size:66px;line-height:80px;padding-top:14px">HAPPY ${pk('NEW YEAR' + bang)}</div>${p(18, 27, 600, T.l, `color:${NAVY};padding-top:6px`)}${p(14.5, 24, 600, br(T.a, 'TRVLER.co', 'memory,'), 'padding-top:12px')}`],
    photo: [270, `<div style="padding-top:18px">${crop(D, D.photo, 566, 'border-radius:16px')}</div>`],
    places: [232, `<div class="h" style="font-size:36px;line-height:42px;padding-top:16px">10 PLACES THAT RING IN<br>THE NEW YEAR ${pk('IN STYLE')}</div>${p(14.5, 24, 600, br(T.f, 'midnight grape', 'unforgettable'), 'padding-top:14px')}${p(19, 28, 500, T.q, `color:${PINK};font-weight:700;padding-top:18px`)}`],
    button: [66, `<div style="padding-top:6px"><span class="btn" style="font-size:22px;line-height:46px;padding:0 34px">FIND YOUR COUNTDOWN${arrow}</span></div>`],
    close: [150, `${p(14.5, 26, 560, T.c, 'padding-top:10px')}${p(17, 26, 400, T.s, `color:${NAVY};font-weight:700;padding-top:20px`)}`] }) +
  board('m', M, {
    logo: [100, `<div style="padding-top:50px">${crop(M, M.logo, 112)}</div>`],
    intro: [410, `<div class="h" style="font-size:64px;line-height:68px;padding-top:22px">HAPPY<br>${pk('NEW YEAR' + bang)}</div>${p(19, 27, 340, T.l, `color:${NAVY};font-weight:700;padding-top:18px`)}${p(17, 26, 360, br(T.a, 'thank', 'TRVLER.co', 'has a', 'memory,', 'many'), 'padding-top:12px')}`],
    photo: [239, `<div style="padding-top:18px">${crop(M, M.photo, 328, 'border-radius:25px')}</div>`],
    places: [348, `<div class="h" style="font-size:37px;line-height:42px;padding-top:4px">10 PLACES THAT<br>RING IN THE<br>NEW YEAR ${pk('IN STYLE')}</div>${p(17, 26, 370, br(T.f, 'Harbour', 'tradition,', 'Khalifa', 'unforgettable', 'welcomes the'), 'padding-top:14px')}${p(18.5, 27, 360, T.q, `color:${PINK};font-weight:700;padding-top:18px`)}`],
    button: [82, `<div style="padding-top:14px"><span class="btn" style="font-size:25px;line-height:52px;padding:0 26px">FIND YOUR COUNTDOWN${arrow}</span></div>`],
    close: [180, `${p(17, 26, 310, T.c, 'padding-top:16px')}${p(18, 26, 300, T.s, `color:${NAVY};font-weight:700;padding-top:16px`)}`] })
const id = process.argv[2], c = { d: D, m: M }[id]; if (!c) throw 'say d or m'
fs.writeFileSync(`${root}/exports/art-${id}.html`, html.replace(/<div class="b" id="(\w)"/g, (t, i) => i === id ? t : t.replace('style="', 'style="display:none;')))
const b = await puppeteer.launch({ executablePath: '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', args: ['--allow-file-access-from-files'] })
const pg = await b.newPage(); await pg.setViewport({ width: 700, height: 900, deviceScaleFactor: c.dpr })
  await pg.goto(X + `art-${id}.html`, { waitUntil: 'networkidle0' }); await pg.evaluate(() => document.fonts.ready)
  const cut = await pg.evaluate(id => [...document.querySelectorAll(`#${id} .s`)].filter(e => e.scrollHeight > e.offsetHeight).map(e => `${id} ${e.dataset.n}: ${e.scrollHeight} > ${e.offsetHeight}`), id); if (cut.length) console.log('CUT OFF', cut)
  const gaps = await pg.evaluate(id => [...document.querySelectorAll(`#${id} .s`)].map(e => e.dataset.n + ' free ' + (e.getBoundingClientRect().bottom - Math.max(...[...e.querySelectorAll('div,span')].map(x => x.getBoundingClientRect().bottom)))).join(', '), id); console.log(id, gaps)
  for (const e of await pg.$$(`#${id} .s`)) { const n = await e.evaluate(x => x.dataset.n), jpg = n === 'photo', f = `${root}/img/${id}-${n}-${VER[id]}.${jpg ? 'jpg' : 'png'}`
    await e.screenshot({ path: f, type: jpg ? 'jpeg' : 'png', ...(jpg ? { quality: 86 } : {}) }); console.log(path.basename(f), Math.round(fs.statSync(f).size / 1024) + 'KB') }
  await (await pg.$('#' + id)).screenshot({ path: `${root}/exports/board-${id}.png` })
await b.close()
