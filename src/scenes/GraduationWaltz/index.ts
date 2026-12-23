import type { G, Scene } from '../types'
import { layer, reflect, sway, tile } from '../kit'
import { drawChar } from '../../components/SpriteAnimation/sprites'
import { CAPTIONS } from '../../data/story'
import { TAU, mod } from '../../utils/math'
import type { Expr } from '../../data/characters'

/** One full turn takes four bars; each bar has four stepping frames. */
export function waltzCouple(g: G, bars: number, t: number, x: number, y: number, e: Expr) {
  const th = (bars / 4) * TAU
  const k = mod(Math.floor((th + TAU / 8) / (TAU / 4)), 4)
  const frame = Math.floor(mod(bars, 1) * 4)
  const c = Math.cos(th)
  const side = k === 0 || k === 2
  const gap = side ? (k === 0 ? -1 : 1) * (8 + 3 * Math.abs(c)) : -c * 7
  const lift = [0, 1, 2, 1][frame]
  const him = (part: 'under' | 'over' | 'all', dy: number) => drawChar(g, { who: 'him', outfit: 'grad', anim: k === 1 ? 'wback' : k === 3 ? 'wfront' : 'wside', frame, t, x: x + gap + (k === 1 ? -5 : k === 3 ? -9 : 0), y: y + dy, flip: k === 2, expr: e, part, headView: k === 1 ? 'back' : k === 3 ? 'front' : 'side' })
  const her = (part: 'under' | 'over' | 'all', dy: number) => drawChar(g, { who: 'her', outfit: 'grad', anim: k === 1 ? 'wfront' : k === 3 ? 'wback' : 'wside', frame, t, x: x - gap + (k === 1 ? 9 : k === 3 ? 5 : 0), y: y + dy, flip: k === 0, expr: e, part, headView: k === 1 ? 'front' : k === 3 ? 'back' : 'side' })
  const L = -lift * 0.5
  if (k === 1) { her('all', L - 4); him('all', L + 1) }
  else if (k === 3) { him('all', L - 4); her('all', L + 1) }
  else { him('under', L); her('under', L); him('over', L); her('over', L) }
}

export const waltz: Scene = {
  id: 'waltz',
  layers: ['university/sky', 'university/back', 'university/leaves', 'university/fg'],
  sheets: ['him_grad', 'her_grad'],
  music: 'waltz',
  amb: 'amb_winter',
  ambVol: 0.16,
  duration: 21,
  caption: { text: CAPTIONS.waltz, from: 7.5, to: 13 },
  init(s, tl, env) {
    s.cam = { x: 240, y: env.portrait ? 210 : 192, z: 1 }
    s.pan = 16
    s.bars = 0
    tl.to(s, { pan: -10, duration: 20, ease: 'sine.inOut' }, 0)
    tl.to(s.cam, { y: env.portrait ? 232 : 250, z: env.portrait ? 1.25 : 1.32, duration: 12, ease: 'sine.inOut' }, 3.4)
    // 108 bpm in three: a bar is 1.667 s, then the dance gently slows down
    tl.to(s, { bars: 7.8, duration: 13, ease: 'none' }, 3.4)
    tl.to(s, { bars: 8.98, duration: 4, ease: 'power2.out' }, 16.4)
  },
  draw(g, s, t) {
    tile(g, 'university/sky', t * 4, 0, 540) // a grey day: the cloud cover drifts slowly
    layer(g, 'university/back', s.pan * 0.4)
    sway(g, 'university/leaves', t, s.pan * 0.4, 1.8, 120, 300)
    const x = 240 + (t > 3.4 ? Math.sin((t - 3.4) * 0.4) * 13 : 0)
    const y = 312 + (t > 3.4 ? Math.sin((t - 3.4) * 0.8) * 4 : 0)
    const paint = (c: G) => {
      if (t < 3.4) {
        const reach = t > 2
        const close = Math.max(0, Math.min(1, (t - 2.4) / 1)) * 9
        const pose = { t, fps: 5, y: 312, expr: (t > 1 ? 'blush' : 'smile') as Expr }
        drawChar(c, { ...pose, who: 'him', outfit: 'grad', anim: reach ? 'reach' : 'idle', x: 220 + close })
        drawChar(c, { ...pose, who: 'her', outfit: 'grad', anim: reach ? 'reach' : 'idle', x: 260 - close, flip: true })
      } else waltzCouple(c, s.bars, t, x, y, t > 9 && t < 12 ? 'laugh' : 'smile')
    }
    g.fillStyle = 'rgba(40,46,70,.3)'
    g.beginPath()
    g.ellipse(Math.round(x), y + 2, 27, 5, 0, 0, TAU)
    g.fill()
    reflect(g, y, 0.08, t, paint, 70, 0.5)
    paint(g)
    sway(g, 'university/fg', t, s.pan * 1.4, 2.2, 0, 220)
  },
}
