import type { Scene } from '../types'
import { dark, layer } from '../kit'
import { drawChar, talk } from '../../components/SpriteAnimation/sprites'
import { CAPTIONS } from '../../data/story'
import { audio } from '../../utils/audio'
import { bg, img } from '../../utils/assets'
import { mod, ramp } from '../../utils/math'
import type { Expr } from '../../data/characters'

type Beat = [from: number, him: string, himE: Expr, her: string, herE: Expr]
/** who talks, who listens, who laughs */
const BEATS: Beat[] = [
  [0, 'talk', 'talk', 'listen', 'smile'],
  [3.4, 'talk', 'talk', 'listen', 'blush'],
  [5, 'listen', 'smile', 'talk', 'talk'],
  [8, 'laughsit', 'laugh', 'laughsit', 'laugh'],
  [11, 'drink', 'smile', 'talk', 'talk'],
  [13.6, 'listen', 'blush', 'drink', 'smile'],
  [16.2, 'talk', 'talk', 'listen', 'smile'],
  [18, 'laughsit', 'laugh', 'laughsit', 'laugh'],
]
export const coffee: Scene = {
  id: 'coffee',
  layers: ['cafe/back', 'cafe/chair', 'cafe/table', 'cafe/cup'],
  sheets: ['him_polo', 'her_shirt'],
  music: 'cafe',
  amb: 'amb_cafe',
  ambVol: 0.4,
  duration: 22,
  caption: { text: CAPTIONS.coffee, from: 8.6, to: 14.5 },
  init(s, tl, env) {
    const p = env.portrait
    s.cam = { x: 240, y: p ? 214 : 226, z: p ? 1 : 1.2 }
    s.dim = 0
    tl.to(s.cam, { y: 256, z: p ? 1.25 : 1.6, duration: 6, ease: 'sine.inOut' }, 0.4)
    tl.to(s.cam, { x: p ? 240 : 225, z: p ? 1.4 : 1.95, y: 250, duration: 2.6, ease: 'sine.inOut' }, 10.4)
    tl.to(s.cam, { x: p ? 240 : 255, duration: 2.6, ease: 'sine.inOut' }, 13.4)
    tl.to(s.cam, { x: 240, y: p ? 214 : 236, z: p ? 1.02 : 1.3, duration: 5, ease: 'sine.inOut' }, 17)
    tl.to(s, { dim: 0.42, duration: 4 }, 18)
    tl.call(() => void audio.sfx('clink', 0.35), [], 13.4)
    tl.call(() => void audio.sfx('clink', 0.3, 1.1), [], 16)
  },
  draw(g, s, t) {
    layer(g, 'cafe/back', (240 - s.cam.x) * 0.08)
    const G0 = 312
    let b = BEATS[0], i = 0
    BEATS.forEach((q, k) => { if (t >= q[0]) { b = q; i = k } })
    const lt = t - b[0]
    const next = BEATS[i + 1]?.[0] ?? 99
    const chair = img(bg('cafe/chair'))
    for (const f of [0, 1]) {
      g.save()
      g.translate(f ? 296 : 184, 0)
      if (f) g.scale(-1, 1)
      g.fillStyle = 'rgba(8,6,16,.4)'
      g.fillRect(-14, G0 + 1, 50, 3)
      g.drawImage(chair, 0, 0, 60, 58, -17, G0 - 57, 60, 58)
      g.restore()
    }
    const run = (who: 'him' | 'her', part: 'under' | 'over') => {
      const anim = who === 'him' ? b[1] : b[3]
      const e = who === 'him' ? b[2] : b[4]
      const drink = anim === 'drink'
      drawChar(g, {
        who, outfit: who === 'him' ? 'polo' : 'shirt', anim, part, t: lt, x: who === 'him' ? 188 : 292, y: G0, flip: who === 'her',
        fps: anim === 'laughsit' ? 8 : 6, loop: !drink, frame: drink ? Math.min(8, Math.floor((lt / (next - b[0])) * 9)) : undefined,
        expr: e === 'talk' ? talk(t + (who === 'her' ? 3 : 0)) : drink && lt > 0.8 && lt < 2 ? 'blink' : e,
      })
    }
    run('him', 'under'); run('her', 'under')
    const table = img(bg('cafe/table'))
    g.fillStyle = 'rgba(8,6,16,.4)'
    g.fillRect(214, G0 + 2, 52, 4)
    g.drawImage(table, 27, 44, 36, 12, 222, G0 - 7, 36, 12)
    g.drawImage(table, 40, 16, 10, 20, 235, G0 - 22, 10, 20)
    g.drawImage(table, 9, 0, 72, 16, 204, G0 - 33, 72, 16)
    const cup = img(bg('cafe/cup'))
    const steam = (x: number, y: number) => {
      for (let k = 0; k < 5; k++) {
        const p = mod(t * 0.35 + k / 5, 1)
        g.fillStyle = `rgba(255,248,232,${0.34 * (1 - p)})`
        g.fillRect(Math.round(x + Math.sin(p * 7 + k) * 2.5), Math.round(y - p * 18), 1 + (k % 2), 2)
      }
    }
    if (b[1] !== 'drink') { g.drawImage(cup, 215, G0 - 43); steam(220, G0 - 44) }
    if (b[3] !== 'drink') { g.save(); g.translate(265, 0); g.scale(-1, 1); g.drawImage(cup, 0, G0 - 43); g.restore(); steam(260, G0 - 44) }
    // the little vase between them
    g.drawImage(img('flowers/hydrangeas'), 136, 0, 18, 18, 231, G0 - 56, 18, 18)
    g.fillStyle = '#dfe9fb'; g.fillRect(237, G0 - 41, 6, 8)
    g.fillStyle = '#a9bce6'; g.fillRect(241, G0 - 41, 2, 8)
    run('him', 'over'); run('her', 'over')
    if (b[1] === 'laughsit') for (let k = 0; k < 3; k++) { // little laugh marks
      const p = mod(t * 1.3 + k / 3, 1)
      g.fillStyle = `rgba(255,243,201,${1 - p})`
      for (const [x, d] of [[172, -1], [308, 1]]) g.fillRect(Math.round(x + d * p * 10), Math.round(222 + k * 7 - p * 8), 3, 1)
    }
    // the lamp breathes a little
    g.fillStyle = `rgba(255,205,120,${0.045 + 0.02 * Math.sin(t * 1.3)})`
    g.fillRect(0, 42, 480, 260)
    dark(g, s.dim * ramp(t, 17, 21), '20,16,44')
  },
}
