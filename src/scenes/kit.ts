import { bg, img } from '../utils/assets'
import { clamp, mod } from '../utils/math'
import type { G, Cue } from './types'
import type { Expr } from '../data/characters'
import { drawChar, talk } from '../components/SpriteAnimation/sprites'
import { heart, heartBurst } from '../components/ParticleSystem/particles'

/** 540px-wide painted layer, with 30px spare on each side for parallax */
export const layer = (g: G, name: string, dx = 0, dy = 0) => g.drawImage(img(bg(name)), Math.round(clamp(dx, -30, 30)) - 30, Math.round(dy))
/** endlessly scrolling layer */
export function tile(g: G, name: string, off: number, dy = 0, period = 480) {
  const im = img(bg(name))
  for (let x = -mod(Math.round(off), period); x < 480; x += period) g.drawImage(im, x, dy)
}
/** foliage: the wind moves the crown more than the trunk */
export function sway(g: G, name: string, t: number, dx = 0, amp = 1.6, y0 = 90, y1 = 300, tiled = false) {
  const im = img(bg(name))
  const w = im.width
  for (let y = y0; y < y1; y += 5) {
    const k = clamp((y1 - y) / (y1 - y0))
    const o = Math.round(Math.sin(t * 1.1 + y * 0.045) * amp * k + Math.sin(t * 0.43 + 1) * amp * k)
    if (tiled) for (let x = -mod(Math.round(-dx), 480); x < 480; x += 480) g.drawImage(im, 0, y, w, 5, x + o, y, w, 5)
    else g.drawImage(im, 0, y, w, 5, Math.round(clamp(dx, -30, 30)) - 30 + o, y, w, 5)
  }
}
export const sprite = (g: G, name: string, x: number, y: number) => g.drawImage(img(bg(name)), Math.round(x), Math.round(y))

const mirror = typeof document !== 'undefined' ? document.createElement('canvas') : (null as never)
if (mirror) {
  mirror.width = 480
  mirror.height = 130
}
/** faint wavering reflection of whatever `paint` draws standing on groundY */
export function reflect(g: G, groundY: number, alpha: number, t: number, paint: (g: G) => void, len = 100, wave = 1.2) {
  const m = mirror.getContext('2d')!
  m.clearRect(0, 0, 480, 130)
  m.save()
  m.translate(0, -(groundY - 120))
  paint(m)
  m.restore()
  g.save()
  for (let i = 0; i < len; i += 2) {
    g.globalAlpha = alpha * (1 - i / len)
    g.drawImage(mirror, 0, 118 - i, 480, 2, Math.round(Math.sin(t * 2.4 + i * 0.35) * wave * (i / 40 + 0.3)), Math.round(groundY + 3 + i), 480, 2)
  }
  g.restore()
}

export const dark = (g: G, a: number, c = '6,11,38') => {
  if (a <= 0) return
  g.fillStyle = `rgba(${c},${a})`
  g.fillRect(0, 0, 480, 420)
}

/** Shared behaviour of "him" in the NO worlds: enter, act, react to her answer. */
export function suitor(g: G, o: { outfit: string; x: number; y: number; t: number; cue: Cue; enter: 'walk' | 'run' | null; act: string; actExpr?: Expr; fps?: number; from?: number; dur?: number; flip?: boolean }) {
  const { t, cue } = o
  const dur = o.dur ?? 1.6
  const act = o.actExpr ?? 'smile'
  const expr: Expr = cue.yes >= 0 ? 'laugh' : cue.no >= 0 ? (cue.no < 0.7 ? 'nervous' : 'smile') : cue.talking ? talk(t, act) : act
  if (o.enter && t < dur) {
    const p = t / dur
    drawChar(g, { who: 'him', outfit: o.outfit, anim: o.enter, t, fps: o.enter === 'run' ? 13 : 10, x: o.x - (o.from ?? 95) * (1 - p), y: o.y, expr: 'smile', shadow: true })
    return false
  }
  const jump = cue.yes >= 0 && (o.outfit === 'casual')
  const hop = cue.yes >= 0 && !jump ? Math.abs(Math.sin(cue.yes * 7)) * 9 : 0
  drawChar(g, { who: 'him', outfit: o.outfit, anim: jump ? 'happy' : o.act, t: jump ? cue.yes : t, fps: jump ? 9 : (o.fps ?? 7), x: o.x, y: o.y - hop, expr, shadow: true, flip: o.flip })
  if (cue.no >= 0 && cue.no < 0.9) {
    g.fillStyle = '#bfe0ff' // a small comic sweat drop
    const y = o.y - 92 + cue.no * 12
    g.fillRect(o.x + 17, y, 2, 3)
    g.fillRect(o.x + 16, y + 2, 4, 3)
  }
  if (cue.yes >= 0) heartBurst(g, cue.yes, o.x, o.y - 104)
  return true
}
export { heart }
