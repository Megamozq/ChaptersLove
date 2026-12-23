import type { G, Scene } from '../types'
import { heart, layer } from '../kit'
import { drawChar } from '../../components/SpriteAnimation/sprites'
import { CAPTIONS } from '../../data/story'
import { audio } from '../../utils/audio'
import { TAU, clamp, lerp } from '../../utils/math'

/** message bubble; kind: dots while typing, bars of "text", or a small flower-blue heart */
function bubble(g: G, x: number, y: number, a: number, mine: boolean, kind: 'dots' | 'text' | 'heart', t: number, w = 30) {
  if (a <= 0) return
  const s = clamp(a * 1.3)
  const W = Math.round(w * s), H = Math.round(15 * s)
  x = Math.round(x - W / 2)
  y = Math.round(y - H)
  g.save()
  g.globalAlpha = clamp(a * 2)
  const c = mine ? '#5b8ae0' : '#eef4ff'
  g.fillStyle = '#0b1233'
  g.fillRect(x - 1, y + 1, W + 2, H - 2)
  g.fillRect(x + 1, y - 1, W - 2, H + 2)
  g.fillStyle = c
  g.fillRect(x, y + 1, W, H - 2)
  g.fillRect(x + 1, y, W - 2, H)
  const tx = mine ? x + 5 : x + W - 9
  g.fillRect(tx, y + H, 4, 2)
  g.fillRect(tx + (mine ? 0 : 2), y + H + 2, 2, 1)
  if (s >= 1) {
    g.fillStyle = mine ? '#ffffff' : '#3f63b8'
    if (kind === 'dots') for (let i = 0; i < 3; i++) g.fillRect(x + W / 2 - 7 + i * 5, y + 6 - (Math.sin(t * 7 - i * 0.9) > 0.3 ? 2 : 0), 3, 3)
    else if (kind === 'text') { g.fillRect(x + 4, y + 4, W - 12, 2); g.fillRect(x + 4, y + 9, W - 18, 2) }
    else heart(g, x + W / 2, y + 7, 1)
  }
  g.restore()
}
/** arc of the light between the two phones */
const arc = (p: number) => [lerp(199, 281, p), 262 - Math.sin(p * Math.PI) * 66]

export const distance: Scene = {
  id: 'distance',
  layers: ['rooms/back'],
  sheets: ['him_casual', 'her_tee'],
  music: 'distance',
  duration: 21,
  caption: { text: CAPTIONS.distance, from: 10.5, to: 17 },
  init(s, tl, env) {
    s.cam = { x: 240, y: 225, z: 1 }
    s.link = s.heart = s.glow = 0
    tl.to(s.cam, { y: env.portrait ? 238 : 246, z: env.portrait ? 1.12 : 1.4, duration: 10, ease: 'sine.inOut' }, 0.5)
    const ding = (at: number, r = 1) => tl.call(() => void audio.sfx('notify', 0.4, r), [], at)
    ding(3.6); ding(6.2, 1.1); ding(8, 1.2)
    tl.call(() => void audio.sfx('heart', 0.4), [], 10)
    tl.to(s, { heart: 1, duration: 1.1, ease: 'back.out(2)' }, 10)
    tl.to(s, { link: 1, duration: 3, ease: 'sine.inOut' }, 11)
    tl.to(s, { glow: 1, duration: 3.4, ease: 'sine.in' }, 17)
  },
  draw(g, s, t) {
    layer(g, 'rooms/back')
    // monitor flicker, fairy lights
    g.fillStyle = `rgba(120,170,255,${0.05 + 0.02 * Math.sin(t * 5)})`
    g.fillRect(0, 214, 60, 60)
    for (let i = 0; i < 16; i++) {
      g.fillStyle = `rgba(255,232,170,${0.5 + 0.5 * Math.sin(t * 2 + i * 1.9)})`
      g.fillRect(246 + i * 13, 98 + Math.round(Math.sin((i * 13 + 6) * 0.055) * 9), 2, 2)
    }
    const himSees = (t > 6.2 && t < 7.4) || t > 9.6
    const herSees = (t > 3.6 && t < 5) || (t > 8 && t < 9) || t > 9.6
    const glow = (x: number, on: boolean) => {
      for (let r = 3; r > 0; r--) {
        g.fillStyle = `rgba(150,195,255,${on ? 0.09 : 0.05})`
        g.beginPath()
        g.arc(x, 262, r * 11 + Math.sin(t * 3) * 1.5, 0, TAU)
        g.fill()
      }
    }
    drawChar(g, { who: 'him', outfit: 'casual', anim: himSees ? 'notice' : 'text', t, fps: himSees ? 4 : 9, x: 176, y: 311, expr: t > 9.4 ? 'blush' : himSees ? 'smile' : 'down', shadow: false })
    drawChar(g, { who: 'her', outfit: 'tee', anim: herSees || t < 3.6 ? 'notice' : 'text', t: t < 3.6 ? 0 : t, fps: herSees ? 4 : 9, x: 304, y: 311, flip: true, expr: t > 9.4 ? 'blush' : herSees ? 'smile' : t < 3.6 ? 'neutral' : 'down' })
    glow(195, himSees); glow(285, herSees)
    // conversation
    const pop = (a: number, b: number) => clamp((t - a) * 5) * clamp((b - t) * 4)
    const hx = 178, sx = 302, hy = 214, sy = 218
    bubble(g, hx, hy, pop(1.2, 3.1), true, 'dots', t, 26)
    const fly = clamp((t - 3.1) / 0.5)
    bubble(g, lerp(hx, 206, fly), lerp(hy, 196, fly), pop(3.1, 6), true, 'text', t, 36)
    bubble(g, sx, sy, pop(4.8, 6.1), false, 'dots', t, 26)
    bubble(g, 274, 210, pop(6.1, 8.6), false, 'text', t, 40)
    bubble(g, hx, hy - 8, pop(7, 7.9), true, 'dots', t, 26)
    bubble(g, 204, 190, pop(7.9, 10), true, 'heart', t, 24)
    bubble(g, 278, 194, pop(9, 10.4), false, 'heart', t, 24)
    // stars joining both rooms
    if (s.link > 0) {
      for (let i = 0; i <= 26; i++) {
        const p = i / 26
        if (Math.abs(p - 0.5) * 2 > s.link) continue
        const [x, y] = arc(p)
        const a = 0.55 + 0.45 * Math.sin(t * 4 - i * 0.7)
        const y2 = y + Math.sin(t * 1.7 + i) * 1.6
        g.fillStyle = `rgba(190,218,255,${0.16 + s.glow * 0.25})`
        g.fillRect(x - 3, y2 - 1, 7, 3)
        g.fillStyle = `rgba(240,247,255,${a})`
        g.fillRect(Math.round(x), Math.round(y2), 1 + (i % 3 === 0 ? 1 : 0), 1 + (i % 3 === 0 ? 1 : 0))
        if (i % 4 === 2 || s.glow > 0.4) { g.fillRect(Math.round(x) - 2, Math.round(y2), 5, 1); g.fillRect(Math.round(x), Math.round(y2) - 2, 1, 5) }
      }
    }
    if (s.heart > 0) heart(g, 240, 194 + Math.sin(t * 2) * 2, s.heart > 0.6 ? 2 + (Math.sin(t * 5) > 0.75 ? 1 : 0) : 1, s.heart + s.glow * 1.5)
    if (s.glow > 0) {
      g.fillStyle = `rgba(190,215,255,${s.glow * 0.16})`
      g.fillRect(0, 0, 480, 420)
    }
  },
}
