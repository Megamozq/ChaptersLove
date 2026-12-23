import flowers from '../../data/flowers.json'
import type { Scene } from '../types'
import { STREET, streetBack, streetFront } from '../OpeningScene/street'
import { drawChar } from '../../components/SpriteAnimation/sprites'
import { petals, sparkles } from '../../components/ParticleSystem/particles'
import { img } from '../../utils/assets'
import { clamp, rnd } from '../../utils/math'
import type { Expr } from '../../data/characters'

const HEADS = flowers.heads as number[][]
const SMALL = HEADS.filter((h) => h[4] === 1)
const MEDIUM = HEADS.filter((h) => h[4] === 2)
export const ending: Scene = {
  id: 'ending',
  layers: STREET,
  sheets: ['him_casual', 'her_dress'],
  music: 'ending',
  amb: 'amb_night',
  ambVol: 0.4,
  portrait: 'casual',
  portraitExpr: 'smile',
  init(s, tl, env) {
    const p = env.portrait
    s.cam = { x: 240, y: 240, z: p ? 1.3 : 1.5 }
    s.pan = -8; s.bloom = 0
    tl.to(s, { pan: 0, duration: 16, ease: 'sine.inOut' }, 0)
    tl.to(s, { bloom: 1, duration: 9, ease: 'sine.inOut' }, 1)
    tl.to(s.cam, { y: p ? 232 : 252, z: p ? 1.06 : 1.1, duration: 16, ease: 'sine.inOut' }, 3)
  },
  draw(g, s, t, { cue }) {
    streetBack(g, t, s.pan)
    const Y = 308
    const bush = (front: boolean) => {
      for (let i = 0; i < 46; i++) {
        const side = i % 2 ? 1 : -1
        const f = i % 4 < 2
        if (f !== front) continue
        const d = 34 + rnd(i, 1) * 66
        const q = clamp(s.bloom * 1.7 - (d / 100) * 0.7 - rnd(i, 2) * 0.12)
        if (q <= 0) continue
        const pool = rnd(i, 3) > 0.6 ? MEDIUM : SMALL
        const h = pool[Math.floor(rnd(i, 4) * pool.length)]
        const w = Math.max(2, Math.round(h[2] * q))
        const x = 240 + side * d + Math.sin(t * 1.2 + i) * 0.8 + s.pan * 0.8
        const y = Y + (front ? 6 + rnd(i, 5) * 9 : -4 - rnd(i, 5) * 7) - w * 0.55
        const lf = flowers.leaves[2 + (i % 2)] as number[]
        g.drawImage(img('flowers/hydrangeas'), lf[0], lf[1], lf[2], lf[3], Math.round(x - 10 * q), Math.round(y + w * 0.2), Math.round(lf[2] * q), Math.round(lf[3] * q))
        g.drawImage(img('flowers/hydrangeas'), h[0], h[1], h[2], h[3], Math.round(x - w / 2), Math.round(y - w / 2), w, w)
      }
    }
    bush(false)
    // look at you, look at each other, then up at the moon
    const moon = t > 7.5
    const glance = !moon ? t > 2.4 : (t > 12.5 && t < 15.5) || (cue.done && Math.sin(t * 0.5) > 0.55)
    const expr: Expr = t > 3.6 && t < 5.4 ? 'laugh' : 'blush'
    for (const who of ['him', 'her'] as const)
      drawChar(g, { who, outfit: who === 'him' ? 'casual' : 'dress', anim: moon ? 'holdB' : 'holdF', t, fps: 5, x: (who === 'him' ? 224 : 256) + s.pan * 0.8, y: Y, shadow: 13, expr, headView: glance ? 'side' : moon ? 'back' : 'front', headFlip: glance && who === 'her' })
    bush(true)
    petals(g, t, 0.55 + s.bloom * 0.5, 480, 420, 12, 13)
    sparkles(g, t, 26, [140, 230, 200, 90], '200,224,255')
    streetFront(g, t, s.pan)
  },
}

/** Reached from the NO route: a kind good night, nothing more. */
export const goodnight: Scene = {
  id: 'goodnight',
  layers: STREET,
  sheets: ['him_casual'],
  music: 'opening',
  amb: 'amb_night',
  ambVol: 0.5,
  portrait: 'casual',
  portraitExpr: 'smile',
  init(s, tl, env) {
    s.cam = { x: 240, y: env.portrait ? 240 : 252, z: env.portrait ? 1.16 : 1.1 }
    s.pan = 6
    tl.to(s, { pan: -6, duration: 20, ease: 'sine.inOut' }, 0)
  },
  draw(g, s, t, { cue }) {
    streetBack(g, t, s.pan)
    drawChar(g, { who: 'him', outfit: 'casual', anim: 'front', t, fps: 5, x: 240 + s.pan * 0.8, y: 306, shadow: true, expr: cue.talking && Math.sin(t * 19) > 0 ? 'talk' : 'smile' })
    petals(g, t, 0.3)
    streetFront(g, t, s.pan)
  },
}
