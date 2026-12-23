import { bg, img } from '../../utils/assets'
import type { G, Scene } from '../types'
import { heart, layer, reflect, sprite, suitor } from '../kit'
import { drawChar } from '../../components/SpriteAnimation/sprites'
import { label, petals, rain, ripples, snow, sparkles, twinkle } from '../../components/ParticleSystem/particles'
import { audio } from '../../utils/audio'
import { TAU, clamp, lerp, mod, ramp, rnd } from '../../utils/math'

const base = (id: string, layers: string[], outfit: string, extra: Partial<Scene> & Pick<Scene, 'draw'>): Scene => ({
  id, layers: layers.map((l) => `no/${l}`), sheets: [`him_${outfit}`], music: 'playful', portrait: outfit, portraitExpr: 'smile',
  init(s, tl, env) {
    s.cam = { x: 240, y: env.portrait ? 224 : 226, z: 1 }
    s.pan = 14
    tl.to(s, { pan: -6, duration: 14, ease: 'sine.out' }, 0)
    tl.to(s.cam, { y: env.portrait ? 246 : 258, z: env.portrait ? 1.14 : 1.14, duration: 7, ease: 'sine.inOut' }, 0.6)
  },
  ...extra,
})

const no1 = base('no1', ['city_back', 'city_ground'], 'casual', {
  layers: ['no/city_back', 'no/city_ground', 'walk/umbrella'],
  amb: 'amb_rain', ambVol: 0.5,
  draw(g, s, t, { cue }) {
    layer(g, 'no/city_back', s.pan * 0.3)
    layer(g, 'no/city_ground', s.pan * 0.8)
    const x = 236
    const paint = (c: G) => {
      const there = t > 1.6
      const px = there ? x : x - 95 * (1 - t / 1.6)
      const y = 306 - 134 + (there ? Math.round(Math.sin(t * 2)) : Math.round(Math.abs(Math.sin(t * 12))))
      const hop = cue.yes >= 0
      if (!hop) { c.fillStyle = '#cfdcf5'; c.fillRect(Math.round(px + 14), y + 6, 1, 66); c.fillStyle = '#7f93c4'; c.fillRect(Math.round(px + 15), y + 6, 1, 66) }
      suitor(c, { outfit: 'casual', x, y: 306, t, cue, enter: 'walk', act: 'offer', actExpr: 'blush', fps: 5 })
      const fly = hop ? cue.yes * 60 : 0
      sprite(c, 'walk/umbrella', px + 14 - 52 + fly, y - fly * 1.4)
    }
    reflect(g, 306, 0.22, t, paint, 90, 1.2)
    paint(g)
    ripples(g, t, 1, 296, 418)
    rain(g, t, 1)
  },
})

const no2 = base('no2', ['castle_back', 'castle_ground'], 'knight', {
  draw(g, s, t, { cue }) {
    layer(g, 'no/castle_back', s.pan * 0.35)
    layer(g, 'no/castle_ground', s.pan * 0.8)
    const x = 236, y = 312
    const up = suitor(g, { outfit: 'knight', x, y, t, cue, enter: 'run', act: cue.yes >= 0 ? 'win' : 'kneel', actExpr: 'smile', fps: 6, from: 150 })
    if (up) {
      const a = ramp(t, 1.6, 2.4)
      heart(g, x + 24, y - 66 + Math.sin(t * 2.4) * 2 - (cue.yes >= 0 ? cue.yes * 30 : 0), 2, a * (1 + 0.4 * Math.sin(t * 4)), a)
      for (let i = 0; i < 6; i++) { const q = t * 1.2 + (i * TAU) / 6; g.fillStyle = '#e8f2ff'; g.fillRect(Math.round(x + 24 + Math.cos(q) * 17), Math.round(y - 66 + Math.sin(q) * 11), 1, 1) }
    }
    for (let i = 0; i < 4; i++) { // doves
      const bx = mod(t * (14 + i * 3) + i * 130, 540) - 30, by = 96 + i * 17 + Math.sin(t + i) * 6, w = Math.sin(t * 9 + i) > 0 ? -2 : 1
      g.fillStyle = '#ffffff'; g.fillRect(bx, by, 4, 2); g.fillRect(bx - 2, by + w, 3, 1); g.fillRect(bx + 3, by + w, 3, 1)
    }
    petals(g, t, 0.6)
  },
})

const no3 = base('no3', ['space_sky', 'planet1', 'planet2', 'planet3', 'earth'], 'space', {
  init(s, tl, env) {
    s.cam = { x: 240, y: 200, z: 1 }; s.pan = 20
    tl.to(s, { pan: -14, duration: 20, ease: 'sine.out' }, 0)
    tl.to(s.cam, { y: env.portrait ? 236 : 244, z: env.portrait ? 1.12 : 1.1, duration: 7, ease: 'sine.inOut' }, 0.5)
  },
  draw(g, s, t, { cue }) {
    layer(g, 'no/space_sky', s.pan * 0.2)
    twinkle(g, t, 60, 400, 5)
    sprite(g, 'no/planet3', 262 + s.pan * 0.5, 150 + Math.sin(t * 0.4) * 2)
    sprite(g, 'no/planet1', 86 + s.pan * 0.9, 128 + Math.sin(t * 0.5 + 1) * 3)
    const o = t * 0.5
    sprite(g, 'no/planet2', 300 + Math.cos(o) * 24 + s.pan, 214 + Math.sin(o) * 8)
    const st = mod(t, 3.2) / 0.7
    if (st < 1) for (let i = 0; i < 18; i++) { g.fillStyle = `rgba(230,240,255,${(1 - i / 18) * (1 - st)})`; g.fillRect(Math.round(350 - st * 170 + i * 2), Math.round(110 + st * 60 - i), 2, 1) }
    // a constellation in the shape of a heart, joined one star at a time
    const H = [[0, -5], [6, -11], [13, -9], [14, -1], [8, 7], [0, 14], [-8, 7], [-14, -1], [-13, -9], [-6, -11]].map(([a, b]) => [240 + a * 1.9, 162 + b * 1.7])
    const n = clamp((t - 2) * 3.4, 0, 10)
    H.forEach(([x, y], i) => {
      if (i > n) return
      const [x2, y2] = H[(i + 1) % 10]
      const f = clamp(n - i)
      g.fillStyle = 'rgba(141,192,247,.6)'
      for (let k = 0; k < 12 * f; k += 1.5) g.fillRect(Math.round(lerp(x, x2, k / 12)), Math.round(lerp(y, y2, k / 12)), 1, 1)
      g.fillStyle = '#ffffff'; g.fillRect(Math.round(x) - 1, Math.round(y), 3, 1); g.fillRect(Math.round(x), Math.round(y) - 1, 1, 3)
    })
    sprite(g, 'no/earth', -30 + s.pan * 0.4, 322)
    const p = ramp(t, 0, 2.2)
    const x = 232 - (1 - p) * 130, y = 300 + Math.sin(t * 1.1) * 5 + (1 - p) * 40 - (cue.yes >= 0 ? cue.yes * 34 : 0)
    suitor(g, { outfit: 'space', x, y, t: t + 5, cue, enter: null, act: 'float', actExpr: 'smile', fps: 5 })
    // helmet glass
    const hx = Math.round(x + 4), hy = Math.round(y - 82)
    g.strokeStyle = 'rgba(215,232,255,.85)'; g.lineWidth = 1
    g.fillStyle = 'rgba(150,195,255,.13)'
    g.beginPath(); g.arc(hx + 0.5, hy + 0.5, 21, 0, TAU); g.fill(); g.stroke()
    g.fillStyle = 'rgba(255,255,255,.75)'; g.fillRect(hx - 14, hy - 11, 2, 6); g.fillRect(hx - 12, hy - 14, 4, 2)
    g.fillStyle = '#7f92c4'; g.fillRect(hx - 11, hy + 18, 22, 3)
    sparkles(g, t, 20, [120, 150, 240, 170], '190,218,255')
  },
})

const no4 = base('no4', ['beach_back', 'beach_water', 'beach_ground'], 'blazer', {
  amb: 'amb_winter', ambVol: 0.18,
  draw(g, s, t, { cue }) {
    layer(g, 'no/beach_back', s.pan * 0.2)
    g.save(); g.globalAlpha = 0.75 + 0.25 * Math.sin(t * 1.4)
    layer(g, 'no/beach_water', s.pan * 0.4 + Math.sin(t * 0.7) * 5)
    g.restore(); g.save(); g.globalAlpha = 0.45 + 0.3 * Math.sin(t * 1.4 + 2)
    layer(g, 'no/beach_water', s.pan * 0.4 - Math.sin(t * 0.7) * 7, 1)
    g.restore()
    layer(g, 'no/beach_ground', s.pan * 0.8)
    const tide = 296 + Math.sin(t * 0.8) * 5
    for (let x = 0; x < 480; x += 2) { const y = tide + Math.sin(x * 0.045 + t * 0.6) * 2.5; g.fillStyle = '#eef4ff'; g.fillRect(x, Math.round(y), 2, 2); g.fillStyle = 'rgba(150,170,215,.5)'; g.fillRect(x, Math.round(y) - 7, 2, 7) }
    for (let i = 0; i < 5; i++) { const x = mod(t * (9 + i * 2) + i * 97, 540) - 30, y = 128 + i * 11 + Math.sin(t * 1.2 + i) * 4, w = Math.sin(t * 6 + i * 2) > 0 ? -2 : 1; g.fillStyle = '#3a3458'; g.fillRect(x, y, 2, 1); g.fillRect(x - 3, y + w, 3, 1); g.fillRect(x + 2, y + w, 3, 1) }
    // he watches the sun first, then turns around
    const looking = t > 1.6 && t < 3.4 && cue.yes < 0
    suitor(g, { outfit: 'blazer', x: 226, y: 322, t, cue, enter: 'walk', act: looking ? 'back' : cue.yes >= 0 ? 'front' : 'offer', actExpr: 'smile', fps: 5 })
    sparkles(g, t, 40, [150, 230, 180, 66], '255,240,200')
  },
})

const no5 = base('no5', ['winter_back', 'winter_ground'], 'winter', {
  amb: 'amb_winter', ambVol: 0.4,
  draw(g, s, t, { cue }) {
    layer(g, 'no/winter_back', s.pan * 0.25)
    layer(g, 'no/winter_ground', s.pan * 0.8)
    for (let k = 0; k < 6; k++) { const p = mod(t * 0.2 + k / 6, 1); g.fillStyle = `rgba(240,246,255,${0.5 * (1 - p)})`; g.fillRect(Math.round(404 + s.pan * 0.8 + p * 12 + Math.sin(p * 6) * 2), Math.round(246 - p * 34), 3 + p * 5, 3 + p * 3) }
    // the snow heart grows, handful by handful
    const q = clamp((t - 1.8) / 4.2)
    const cx = 272, by = 320, size = 6 + Math.floor(q * 12) * 1.55
    g.fillStyle = 'rgba(90,125,200,.35)'; g.fillRect(cx - size - 4, by - 1, size * 2 + 8, 4)
    const cy = by - size * 0.98
    for (let y = -26; y <= 30; y++) for (let x = -30; x <= 30; x++) {
      const a = (x / size) * 1.15, b = (-y / size) * 1.15 + 0.08
      const fv = (a * a + b * b - 1) ** 3 - a * a * b * b * b
      if (fv > 0.22) continue
      if (fv > 0) { g.fillStyle = '#7f9fdc'; g.fillRect(cx + x, Math.round(cy + y), 1, 1); continue }
      const lit = -x * 0.5 - y * 0.8
      g.fillStyle = lit > size * 0.45 ? '#ffffff' : lit < -size * 0.42 ? '#a9c4f2' : rnd(x + 40, y) > 0.94 ? '#c9dcfa' : '#e6f0ff'
      g.fillRect(cx + x, Math.round(cy + y), 1, 1)
    }
    const building = q < 1 && cue.yes < 0
    suitor(g, { outfit: 'winter', x: building ? 236 : 226, y: 320, t, cue, enter: 'walk' as const, act: building ? 'build' : cue.yes >= 0 ? 'front' : 'present', actExpr: building ? 'down' : 'smile', fps: building ? 8 : 5, dur: 0 })
    if (building) for (let i = 0; i < 10; i++) { const p = mod(t * 2 + rnd(i), 1); g.fillStyle = '#ffffff'; g.fillRect(Math.round(250 + rnd(i, 2) * 24 + p * 4), Math.round(300 - Math.sin(p * 3.1) * 12), 2, 2) }
    if (q >= 1) sparkles(g, t, 18, [244, 268, 58, 50], '255,255,255')
    snow(g, t, 0.9)
  },
})

const no6 = base('no6', ['battle_back', 'battle_ground', 'monster'], 'knight', {
  init(s, tl, env) {
    const p = env.portrait
    s.cam = { x: 240, y: p ? 224 : 222, z: 1 }; s.pan = 10; s.hp = 100; s.hx = 176; s.hit = 0; s.calm = 0
    tl.to(s, { pan: -6, duration: 14, ease: 'sine.out' }, 0)
    tl.to(s.cam, { y: p ? 246 : 256, z: p ? 1.06 : 1.12, duration: 6, ease: 'sine.inOut' }, 0.5)
    ;[1.6, 3.4, 5.2].forEach((at, i) => {
      tl.to(s, { hx: 198, duration: 0.25, ease: 'power2.in' }, at)
      tl.call(() => void audio.sfx('slash', 0.35, 1 + i * 0.1), [], at + 0.22)
      tl.fromTo(s, { hit: 1 }, { hit: 0, duration: 0.8, immediateRender: false }, at + 0.3)
      tl.to(s, { hp: [64, 28, 0][i], duration: 0.5 }, at + 0.32)
      tl.to(s, { hx: 180, duration: 0.5, ease: 'power2.out' }, at + 0.75)
    })
    tl.to(s, { calm: 1, duration: 1.2, ease: 'back.out(1.6)' }, 6.2)
    tl.call(() => void audio.sfx('heart', 0.4), [], 6.3)
  },
  draw(g, s, t, { cue }) {
    layer(g, 'no/battle_back', s.pan * 0.3)
    layer(g, 'no/battle_ground', s.pan * 0.8)
    const Y = 314
    // Loneliness: once defeated it turns out to be small, round and rather sweet
    const f = Math.floor(t * 4) % 4
    const shake = s.hit > 0 ? Math.round(Math.sin(t * 70) * 5 * s.hit) : 0
    g.save()
    if (s.calm < 1) {
      const k = 1 - s.calm * 0.7
      g.globalAlpha = 1 - s.calm * 0.9
      g.fillStyle = 'rgba(10,8,34,.4)'; g.fillRect(262 - 44 * k + 26, Y + 1, 88 * k, 4)
      const im = spriteImg('no/monster')
      if (s.hit > 0.7) g.filter = 'brightness(2)'
      g.drawImage(im, f * 120, 0, 120, 116, Math.round(288 - 60 * k + shake), Math.round(Y - 112 * k + Math.sin(t * 2) * 1.5), Math.round(120 * k), Math.round(116 * k))
    }
    g.restore()
    if (s.calm > 0.3) {
      const x = 286, y = Y - 13 - Math.abs(Math.sin(t * 4)) * 5
      g.fillStyle = 'rgba(10,8,34,.35)'; g.fillRect(x - 11, Y + 1, 22, 3)
      for (const [r, c] of [[13, '#5b8ae0'], [11, '#a9d0ff']] as const) { g.fillStyle = c; g.beginPath(); g.arc(x, y, r, 0, TAU); g.fill() }
      g.fillStyle = '#e8f4ff'; g.fillRect(x - 7, y - 7, 5, 3)
      g.fillStyle = '#1b2550'; g.fillRect(x - 6, y - 2, 2, 4); g.fillRect(x + 3, y - 2, 2, 4); g.fillRect(x - 3, y + 4, 1, 1); g.fillRect(x - 2, y + 5, 4, 1); g.fillRect(x + 2, y + 4, 1, 1)
      g.fillStyle = '#f5a9a0'; g.fillRect(x - 9, y + 2, 3, 1); g.fillRect(x + 6, y + 2, 3, 1)
      heart(g, x + 14, y - 16 + Math.sin(t * 3) * 2, 1, 0.8)
    }
    const swing = [1.6, 3.4, 5.2].map((a) => t - a).find((d) => d >= 0 && d < 0.85)
    const win = t > 6.4 || cue.yes >= 0
    drawChar(g, { who: 'him', outfit: 'knight', anim: win ? 'win' : swing !== undefined ? 'slash' : 'guard', t, frame: swing !== undefined && !win ? Math.min(5, Math.floor(swing * 8)) : undefined, fps: 6, x: s.hx, y: Y, expr: cue.no >= 0 && cue.no < 0.8 ? 'nervous' : win ? (cue.talking && Math.sin(t * 19) > 0 ? 'talk' : 'laugh') : cue.talking && Math.sin(t * 19) > 0 ? 'talk' : 'neutral', shadow: true })
    if (swing !== undefined && swing > 0.24 && swing < 0.5) { g.fillStyle = 'rgba(225,240,255,.9)'; for (let i = 0; i < 26; i++) { const a = -1.3 + i * 0.09; g.fillRect(Math.round(226 + Math.cos(a) * 34), Math.round(Y - 50 + Math.sin(a) * 40), 3, 2) } }
    if (s.hit > 0) label(g, '-36', 280, Y - 118 - (1 - s.hit) * 14, `rgba(255,236,186,${s.hit})`, 2)
    // RPG windows
    const bar = (x: number, y: number, name: string, v: number, c: string) => {
      g.fillStyle = '#0b1233'; g.fillRect(x, y, 78, 22); g.fillStyle = '#7f93d0'; g.fillRect(x + 1, y + 1, 76, 20); g.fillStyle = '#141b4a'; g.fillRect(x + 2, y + 2, 74, 18)
      label(g, name, x + 5, y + 4, '#e8f0ff'); g.fillStyle = '#0b1233'; g.fillRect(x + 5, y + 13, 68, 4); g.fillStyle = c; g.fillRect(x + 5, y + 13, Math.round(0.68 * v), 4)
    }
    bar(150, 164, 'ME + YOU', 100, '#8dc0f7')
    if (s.calm < 0.5) bar(252, 164, 'LONELINESS', s.hp, '#b5b4ee')
    else { g.fillStyle = '#0b1233'; g.fillRect(252, 164, 78, 22); g.fillStyle = '#7f93d0'; g.fillRect(253, 165, 76, 20); g.fillStyle = '#141b4a'; g.fillRect(254, 166, 74, 18); label(g, 'NEW FRIEND!', 259, 172, '#ffecba') }
    sparkles(g, t, 24, [120, 200, 240, 110], win ? '255,236,186' : '181,180,238')
    if (cue.yes >= 0) for (let i = 0; i < 8; i++) heart(g, s.hx + Math.cos(i) * 40, Y - 70 - cue.yes * 40 + Math.sin(i * 2) * 20, 1, 0, clamp(1.4 - cue.yes))
  },
})

const no7 = base('no7', ['garden_back', 'garden_ground', 'garden_fg'], 'casual', {
  draw(g, s, t, { cue }) {
    layer(g, 'no/garden_back', s.pan * 0.25)
    layer(g, 'no/garden_ground', s.pan * 0.7)
    suitor(g, { outfit: 'casual', x: 240, y: 322, t, cue, enter: 'walk', act: 'bouquet', actExpr: 'blush', fps: 5 })
    for (let i = 0; i < 6; i++) { // butterflies
      const x = 240 + Math.sin(t * (0.5 + i * 0.09) + i * 2) * (50 + i * 14), y = 236 + Math.cos(t * (0.7 + i * 0.1) + i) * 30 + Math.sin(t * 3 + i) * 3, w = Math.abs(Math.sin(t * 11 + i)) > 0.45 ? 3 : 1
      g.fillStyle = i % 2 ? '#e8f2ff' : '#b5b4ee'; g.fillRect(Math.round(x - w), Math.round(y - 2), w, 3); g.fillRect(Math.round(x + 1), Math.round(y - 2), w, 3); g.fillStyle = '#26336a'; g.fillRect(Math.round(x), Math.round(y - 2), 1, 4)
    }
    petals(g, t, 1.5)
    layer(g, 'no/garden_fg', s.pan * 1.8)
  },
})

/** The mini-game on the cabinet: catch the falling flowers, then the heart. */
function game(g: G, X: number, Y: number, t: number) {
  g.save()
  g.beginPath(); g.rect(X, Y, 68, 51); g.clip()
  g.fillStyle = '#0b1440'; g.fillRect(X, Y, 68, 51)
  for (let i = 0; i < 14; i++) { g.fillStyle = '#4a69b5'; g.fillRect(X + Math.floor(rnd(i) * 68), Y + Math.floor(rnd(i, 2) * 40), 1, 1) }
  const score = Math.min(9, Math.max(0, Math.floor((t - 1.8) / 0.55)))
  if (t < 7.2) {
    let aim = 34
    for (let i = 0; i < 11; i++) {
      const at = 1.2 + i * 0.55, p = (t - at) / 0.62, x = 9 + rnd(i, 7) * 50
      if (p > 0.1 && p <= 1.05) aim = x
      if (p < 0 || p > 1) continue
      const y = p * 36
      g.fillStyle = i % 2 ? '#8dc0f7' : '#ffffff'; g.fillRect(X + x - 2, Y + y, 5, 2); g.fillRect(X + x - 1, Y + y - 1, 3, 4)
    }
    cart = lerp(cart, aim, 0.35)
    g.fillStyle = '#ffd98a'; g.fillRect(X + Math.round(cart) - 6, Y + 40, 13, 2); g.fillRect(X + Math.round(cart) - 5, Y + 42, 11, 3)
    g.fillStyle = '#22336f'; g.fillRect(X, Y + 46, 68, 5)
    label(g, 'CATCH ' + score, X + 3, Y + 2, '#e8f0ff')
  } else {
    heart(g, X + 34, Y + 22, Math.sin(t * 6) > 0 ? 3 : 2, 0.6)
    if (Math.sin(t * 8) > -0.4) label(g, 'YOU WIN!', X + 19, Y + 41, '#ffecba')
  }
  g.fillStyle = 'rgba(5,8,32,.25)'
  for (let y = 0; y < 51; y += 2) g.fillRect(X, Y + y, 68, 1)
  g.restore()
}
let cart = 34
const no8 = base('no8', ['arcade_back', 'cabinet'], 'casual', {
  init(s, tl, env) {
    s.cam = { x: 240, y: 216, z: 1 }; s.pan = 12; s.prize = 0
    tl.to(s, { pan: -6, duration: 14, ease: 'sine.out' }, 0)
    tl.to(s.cam, { y: env.portrait ? 246 : 256, z: env.portrait ? 1.14 : 1.1, duration: 6, ease: 'sine.inOut' }, 0.4)
    for (let i = 0; i < 9; i++) tl.call(() => void audio.sfx('coin', 0.13, 0.9 + i * 0.04), [], 1.85 + i * 0.55)
    tl.call(() => void audio.sfx('heart', 0.5), [], 7.3)
    tl.to(s, { prize: 1, duration: 1, ease: 'back.out(1.8)' }, 7.4)
  },
  draw(g, s, t, { cue }) {
    layer(g, 'no/arcade_back', s.pan * 0.6)
    for (let i = 0; i < 6; i++) { g.fillStyle = `rgba(141,192,247,${0.05 + 0.05 * Math.sin(t * 5 + i * 1.7)})`; g.fillRect([-10, 48, 106, 332, 390, 448][i] + s.pan * 0.6, 196, 46, 44) }
    sprite(g, 'no/cabinet', 190, 134)
    game(g, 206, 162, t)
    g.fillStyle = `rgba(141,192,247,${0.07 + 0.03 * Math.sin(t * 9)})`; g.fillRect(196, 154, 88, 150)
    const won = t > 7.4 || cue.yes >= 0
    const e = cue.no >= 0 && cue.no < 0.8 ? 'nervous' : cue.talking && Math.sin(t * 19) > 0 ? 'talk' : cue.yes >= 0 ? 'laugh' : 'blush'
    if (won) {
      const celebrate = t < 9.2 || cue.yes >= 0
      drawChar(g, { who: 'him', outfit: 'casual', anim: celebrate ? 'happy' : 'front', t: celebrate ? (cue.yes >= 0 ? cue.yes : t - 7.4) : t, fps: celebrate ? 9 : 5, x: 240, y: 318, expr: celebrate ? 'laugh' : e, shadow: true })
      heart(g, 272, 318 - 66 - s.prize * 14 + Math.sin(t * 2.6) * 2, 2, s.prize, clamp(s.prize))
    } else drawChar(g, { who: 'him', outfit: 'casual', anim: 'play', t, fps: 9, x: 240, y: 318, shadow: true })
    if (won) for (let i = 0; i < 26; i++) { const p = mod(t * 0.35 + rnd(i), 1); g.fillStyle = ['#8dc0f7', '#ffffff', '#b5b4ee', '#ffecba'][i % 4]; g.fillRect(Math.round(150 + rnd(i, 3) * 180 + Math.sin(t * 2 + i) * 5), Math.round(150 + p * 170), 2, Math.sin(t * 8 + i) > 0 ? 2 : 1) }
  },
})
const spriteImg = (n: string) => img(bg(n))
export const noScenes = [no1, no2, no3, no4, no5, no6, no7, no8]
