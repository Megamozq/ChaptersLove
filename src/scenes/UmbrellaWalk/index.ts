import { bg, img } from '../../utils/assets'
import type { G, Scene } from '../types'
import { layer, reflect, sprite, sway, tile } from '../kit'
import { drawChar } from '../../components/SpriteAnimation/sprites'
import { petals, rain, ripples } from '../../components/ParticleSystem/particles'
import { CAPTIONS } from '../../data/story'
import { TAU, clamp, mod, ramp, rnd } from '../../utils/math'

const pair = typeof document !== 'undefined' ? document.createElement('canvas') : (null as never)
if (pair) { pair.width = 130; pair.height = 160 }

function shaft(g: G, x: number, y0: number, y1: number) {
  g.fillStyle = '#cfdcf5'
  g.fillRect(Math.round(x), Math.round(y1), 1, Math.round(y0 - y1))
  g.fillStyle = '#7f93c4'
  g.fillRect(Math.round(x) + 1, Math.round(y1), 1, Math.round(y0 - y1))
  g.fillStyle = '#5a4632'
  g.fillRect(Math.round(x), Math.round(y0), 2, 5)
}
/** drops bouncing off the cloth and running from its ribs */
function canopy(g: G, name: string, x: number, y: number, t: number, wet: number) {
  sprite(g, name, x - 52, y)
  g.fillStyle = 'rgba(225,238,255,.8)'
  for (let i = 0; i < 16 * wet; i++) {
    const p = mod(t * 3 + rnd(i), 1)
    const c = Math.floor(t * 3 + rnd(i))
    const u = rnd(i, c % 91) * 2 - 1
    const yy = y + 36 - 34 * Math.sqrt(1 - u * u)
    if (p < 0.5) { g.fillRect(Math.round(x + u * 50 - p * 5), Math.round(yy - 1 - p * 5), 1, 1); g.fillRect(Math.round(x + u * 50 + p * 5), Math.round(yy - 1 - p * 4), 1, 1) }
  }
  for (const [i, u] of [-50, -30, -10, 10, 30, 50].entries()) {
    const p = mod(t * 0.9 + i * 0.37, 1)
    if (p < 0.8 * wet) g.fillRect(Math.round(x + u), Math.round(y + 36 + p * p * 60), 1, 2)
  }
}

export const umbrella: Scene = {
  id: 'umbrella',
  layers: ['walk/sky', 'walk/clouds', 'walk/far', 'walk/ground', 'walk/leaves', 'walk/rear', 'walk/rearleaves', 'walk/umbrella', 'walk/umbrella_back', 'street/fg'],
  sheets: ['him_knit', 'her_hoodie'],
  music: 'umbrella',
  amb: 'amb_rain',
  ambVol: 0.55,
  duration: 36,
  caption: { text: CAPTIONS.umbrella, from: 19.5, to: 28 },
  init(s, tl, env) {
    const p = env.portrait
    s.cam = { x: 240, y: 214, z: 1 }
    s.sc = 0; s.gap = 32; s.rain = 1; s.petal = 0; s.wipe = 0; s.z = 0.9
    tl.to(s, { sc: 34 * 13.5, duration: 13.5, ease: 'none' }, 0)
    tl.to(s.cam, { y: 250, z: p ? 1.28 : 1.6, duration: 7, ease: 'sine.inOut' }, 0.5)
    tl.to(s, { gap: 26, duration: 2.4, ease: 'sine.inOut' }, 6.5)
    // the camera drifts past a dark tree and settles behind them
    tl.to(s.cam, { x: p ? 240 : 252, duration: 3, ease: 'sine.inOut' }, 9)
    tl.to(s, { wipe: 1, duration: 3, ease: 'sine.inOut' }, 10)
    tl.to(s.cam, { x: 240, y: 236, z: p ? 1.12 : 1.34, duration: 4, ease: 'sine.inOut' }, 11.5)
    tl.to(s.cam, { y: 232, z: p ? 1.24 : 1.62, duration: 11, ease: 'sine.inOut' }, 16) // following...
    tl.to(s, { z: 4.2, duration: 24, ease: 'power1.in' }, 12) // ...then only watching them go
    tl.to(s, { rain: 0.25, duration: 7, ease: 'sine.inOut' }, 27)
    tl.to(s, { petal: 1.6, duration: 6, ease: 'sine.in' }, 29)
  },
  draw(g, s, t) {
    const edge = 640 - s.wipe * 820 // centre of the passing trunk
    const wet = s.rain
    if (s.wipe < 1) {
      layer(g, 'walk/sky')
      tile(g, 'walk/clouds', t * 3 + s.sc * 0.05, 0, 540)
      tile(g, 'walk/far', s.sc * 0.3)
      tile(g, 'walk/ground', s.sc)
      sway(g, 'walk/leaves', t, -s.sc, 1.4, 150, 290, true)
      const Y = 311
      const fr = Math.floor(t * 9.7)
      const hx = 240 - s.gap / 2 - 2, sx = 240 + s.gap / 2 + 2
      const look = (t > 4 && t < 5.8) || (t > 8 && t < 10.4)
      const tilt = Math.round(Math.sin(t * 6.1) * 0.7)
      const ux = hx + 13
      const paint = (c: G) => {
        shaft(c, ux, Y - 60 + tilt, Y - 128 + tilt)
        drawChar(c, { who: 'him', outfit: 'knit', anim: 'umb', frame: fr, t, x: hx, y: Y, expr: look ? 'blush' : 'smile' })
        drawChar(c, { who: 'her', outfit: 'hoodie', anim: 'umb', frame: fr + 4, t, x: sx, y: Y + 1, expr: look ? 'laugh' : 'smile', headFlip: look })
        canopy(c, 'walk/umbrella', ux + 1, Y - 137 + tilt, t, wet)
      }
      g.fillStyle = 'rgba(6,10,34,.35)'
      g.fillRect(hx - 14, Y + 1, s.gap + 34, 4)
      reflect(g, Y, 0.3, t, paint, 100, 1.4)
      paint(g)
      ripples(g, t, wet, 296, 418)
      rain(g, t, wet, 480, 420, 0.22)
    }
    if (s.wipe > 0) {
      g.save()
      g.beginPath()
      g.rect(edge, 0, 900, 420)
      if (s.wipe < 1) g.clip()
      layer(g, 'walk/rear')
      sway(g, 'walk/rearleaves', t, 0, 1.6, 100, 300)
      // perspective: feet on the pavement at depth z, 64 px below eye level
      const k = 1 / s.z
      const gy = Math.round(236 + 62 * k)
      const p = pair.getContext('2d')!
      p.clearRect(0, 0, 130, 160)
      const fr = Math.floor(t * 8.4)
      const near = 1 + ramp(t, 17, 21) * 1.5
      const look = (t > 15 && t < 17) || (t > 21 && t < 23.4)
      const bob = Math.round(Math.abs(Math.sin(t * 6.6)) * 1.2)
      shaft(p, 67, 152 - 60, 152 - 128 + bob)
      drawChar(p, { who: 'him', outfit: 'knit', anim: 'umbB', frame: fr, t, x: 65 - 15 + near, y: 152, headView: look ? 'side' : 'back', expr: 'smile' })
      drawChar(p, { who: 'her', outfit: 'hoodie', anim: 'umbB', frame: fr + 4, t, x: 65 + 15 - near, y: 152, headView: look ? 'side' : 'back', headFlip: true, expr: 'smile' })
      canopy(p, 'walk/umbrella_back', 67, 152 - 137 + bob, t, wet)
      const sc = Math.min(1, 0.92 * k)
      const w = Math.round(130 * sc), h = Math.round(160 * sc)
      const px = 240 - w / 2 + Math.sin(t * 0.5) * 2 * k
      g.fillStyle = 'rgba(6,10,34,.35)'
      g.beginPath(); g.ellipse(240, gy + 1, 30 * sc, 4 * sc, 0, 0, TAU); g.fill()
      g.save() // reflection
      g.globalAlpha = 0.24
      g.translate(0, gy * 2 + 4 * sc)
      g.scale(1, -1)
      g.drawImage(pair, 0, 0, 130, 153, Math.round(px), gy - Math.round(152 * sc), w, Math.round(153 * sc))
      g.restore()
      // distance softens them into silhouettes
      g.drawImage(pair, Math.round(px), gy - Math.round(152 * sc), w, h)
      const fog = clamp((s.z - 1.4) / 4) * 0.5
      if (fog > 0) {
        p.save(); p.globalCompositeOperation = 'source-atop'; p.fillStyle = `rgba(24,40,96,${fog})`; p.fillRect(0, 0, 130, 160); p.restore()
        g.drawImage(pair, Math.round(px), gy - Math.round(152 * sc), w, h)
      }
      ripples(g, t, wet, 268, 418)
      rain(g, t, wet, 480, 420, 0.06)
      g.restore()
    }
    if (s.wipe > 0 && s.wipe < 1) { // the trunk itself
      const x = Math.round(edge)
      for (let y = 0; y < 420; y += 4) {
        const w = 62 + Math.sin(y * 0.03) * 5 + (y > 330 ? (y - 330) * 0.25 : 0)
        g.fillStyle = '#080d26'; g.fillRect(Math.round(x - w / 2), y, Math.round(w), 4)
        g.fillStyle = '#141b40'; g.fillRect(Math.round(x - w / 2), y, 5, 4)
        if ((y / 4) % 3 === 0) { g.fillStyle = '#10163a'; g.fillRect(Math.round(x - 12 + Math.sin(y) * 14), y, 5, 4) }
      }
      const im = img0()
      g.drawImage(im, 380, 0, 160, 210, x - 80, -40, 160, 210)
      g.drawImage(im, 0, 330, 140, 90, x - 80, 336, 140, 90)
    }
    if (s.petal > 0) petals(g, t, s.petal, 480, 420, 8, 34)
  },
}
const img0 = () => img(bg('street/fg'))
