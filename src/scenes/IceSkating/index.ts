import type { G, Scene } from '../types'
import { reflect, tile, layer } from '../kit'
import { drawChar, frameCount } from '../../components/SpriteAnimation/sprites'
import { snow, twinkle } from '../../components/ParticleSystem/particles'
import { CAPTIONS } from '../../data/story'
import { audio } from '../../utils/audio'
import { mod, rnd } from '../../utils/math'

export const skating: Scene = {
  id: 'skating',
  layers: ['rink/sky', 'rink/far', 'rink/trees', 'rink/ice'],
  sheets: ['him_winter', 'her_winter'],
  music: 'skating',
  amb: 'amb_winter',
  ambVol: 0.35,
  duration: 23,
  caption: { text: CAPTIONS.skating, from: 13.6, to: 19.5 },
  init(s, tl, env) {
    const p = env.portrait
    s.cam = { x: 240, y: 200, z: 1 }
    s.sc = 0; s.hx = -70; s.sx = -20; s.sn = 1
    tl.to(s.cam, { y: 250, z: p ? 1.15 : 1.35, duration: 6, ease: 'sine.inOut' }, 0.5)
    tl.to(s, { hx: 214, duration: 3.6, ease: 'sine.out' }, 0)
    tl.to(s, { sx: 262, duration: 3.6, ease: 'sine.out' }, 0)
    tl.to(s, { hx: 219, sx: 261, duration: 0.8, ease: 'sine.inOut' }, 3.6)
    // distance travelled over the ice: glide, stumble, stop, go on
    tl.to(s, { sc: 400, duration: 7.6, ease: 'none' }, 0)
    tl.to(s, { sc: 440, duration: 2.6, ease: 'power2.out' }, 7.6)
    tl.to(s, { sc: 480, duration: 2, ease: 'power1.in' }, 12.2)
    tl.to(s, { sc: 920, duration: 9, ease: 'none' }, 14.2)
    tl.to(s, { sx: 268, duration: 0.7, ease: 'power2.out' }, 7.6)
    tl.to(s, { hx: 226, sx: 264, duration: 0.7, ease: 'power2.inOut' }, 9.4)
    tl.to(s, { hx: 219, sx: 261, duration: 0.9, ease: 'sine.inOut' }, 12.2)
    tl.to(s.cam, { z: p ? 1.3 : 1.7, duration: 1.8, ease: 'sine.inOut' }, 8)
    tl.to(s.cam, { z: p ? 1.05 : 1.15, y: 232, duration: 5, ease: 'sine.inOut' }, 14)
    tl.to(s, { sn: 1.7, duration: 4 }, 19)
    for (const at of [0.4, 1.4, 2.4, 3.6, 5, 6.4, 14.4, 15.9, 17.4, 18.9]) tl.call(() => void audio.sfx('skate', 0.3, 0.9 + rnd(at) * 0.3), [], at)
    tl.call(() => void audio.sfx('skate', 0.5, 1.5), [], 7.7)
  },
  draw(g, s, t) {
    layer(g, 'rink/sky')
    twinkle(g, t, 18, 150, 3)
    tile(g, 'rink/far', s.sc * 0.22)
    tile(g, 'rink/trees', s.sc * 0.5)
    for (let i = 0; i < 48; i++) { // bulbs that blink
      if (Math.sin(t * 2.6 + i * 2.1) < 0.2) continue
      const x = mod(i * 10 + 5 - s.sc * 0.5, 480)
      g.fillStyle = i % 2 ? '#fff6d8' : '#dcefff'
      const lx = mod(i * 10 + 5, 120)
      g.fillRect(Math.round(x), Math.round(177 + Math.sin((Math.PI * lx) / 120) * 20), 2, 2)
    }
    tile(g, 'rink/ice', s.sc)
    const Y = 326
    const stumble = t > 7.6 && t < 9.7
    const held = t >= 9.7 && t < 12.2
    const roll = t < 3.7 ? 'skate' : t < 7.6 ? 'skatehold' : t < 14.2 ? 'glidehold' : mod(t, 6) < 2.4 ? 'glidehold' : 'skatehold'
    const paint = (c: G) => {
      const f = (a: string) => ({ t, fps: a === 'glidehold' ? 6 : 9, y: Y })
      if (stumble) {
        drawChar(c, { who: 'him', outfit: 'winter', anim: t < 8.5 ? 'glidehold' : 'help', ...f('help'), x: s.hx, expr: 'nervous' })
        drawChar(c, { who: 'her', outfit: 'winter', anim: 'wobble', t: t - 7.6, fps: 11, y: Y, x: s.sx, expr: 'nervous', blink: false })
      } else if (held) {
        const e = t > 10.5 ? 'laugh' : 'smile'
        drawChar(c, { who: 'her', outfit: 'winter', anim: 'helped', ...f('helped'), x: s.sx, flip: true, expr: e, part: 'under' })
        drawChar(c, { who: 'him', outfit: 'winter', anim: 'help', ...f('help'), x: s.hx, expr: e })
        drawChar(c, { who: 'her', outfit: 'winter', anim: 'helped', ...f('helped'), x: s.sx, flip: true, part: 'over' })
      } else {
        const n = frameCount('him', 'winter', roll)
        const fr = Math.floor(t * (roll === 'glidehold' ? 6 : 9)) % n
        const e = t > 12.2 && t < 15 ? 'laugh' : 'smile'
        drawChar(c, { who: 'him', outfit: 'winter', anim: roll, frame: fr, t, x: s.hx, y: Y, expr: e })
        drawChar(c, { who: 'her', outfit: 'winter', anim: roll, frame: fr, t, x: s.sx, y: Y, expr: e === 'laugh' ? e : 'blush', headFlip: t > 16.4 && t < 18.2 })
      }
    }
    g.fillStyle = 'rgba(52,92,170,.35)'
    g.fillRect(Math.round(s.hx - 14), Y + 1, 30, 3)
    g.fillRect(Math.round(s.sx - 14), Y + 1, 30, 3)
    reflect(g, Y, 0.32, t, paint, 84, 0.7)
    paint(g)
    const moving = !(t > 9.4 && t < 12.6)
    if (moving) for (let i = 0; i < 14; i++) { // shavings from the blades
      const p = mod(t * 2.4 + rnd(i), 1)
      const x = (i % 2 ? s.hx : s.sx) - 10 - p * 22
      g.fillStyle = `rgba(255,255,255,${1 - p})`
      g.fillRect(Math.round(x), Math.round(Y - Math.sin(p * 3) * 5 * rnd(i, 2)), 1, 1)
    }
    snow(g, t, s.sn, 480, 420, mod(s.sc, 100000))
  },
}
