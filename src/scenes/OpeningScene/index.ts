import type { Scene } from '../types'
import { STREET, streetBack, streetFront } from './street'
import { drawChar, talk } from '../../components/SpriteAnimation/sprites'
import { heartBurst, petals } from '../../components/ParticleSystem/particles'
import type { Expr } from '../../data/characters'

export const opening: Scene = {
  id: 'opening',
  layers: STREET,
  sheets: ['him_casual', 'her_dress'],
  music: 'opening',
  amb: 'amb_night',
  ambVol: 0.5,
  portrait: 'casual',
  portraitExpr: 'nervous',
  init(s, tl, env) {
    s.cam = { x: 240, y: env.portrait ? 210 : 236, z: 1 }
    s.pan = 24
    tl.to(s, { pan: 0, duration: 15, ease: 'sine.out' }, 0)
    tl.to(s.cam, { y: env.portrait ? 240 : 254, z: env.portrait ? 1.16 : 1.12, duration: 16, ease: 'sine.inOut' }, 1)
  },
  draw(g, s, t, { cue }) {
    streetBack(g, t, s.pan)
    const y = 306
    const yes = cue.yes >= 0
    const q = cue.line >= 4
    const tuck = !yes && ((t > 6 && t < 7.6) || (t > 17 && t < 18.6))
    const herE: Expr = yes ? 'laugh' : q ? 'blush' : cue.line >= 2 ? 'smile' : 'neutral'
    const himE: Expr = yes ? 'laugh' : cue.no >= 0 ? 'sad' : cue.talking ? talk(t, q ? 'blush' : 'nervous') : q ? 'blush' : cue.line >= 2 ? 'smile' : 'nervous'
    drawChar(g, { who: 'him', outfit: 'casual', anim: yes ? 'happy' : cue.no >= 0 ? 'sad' : q ? 'reach' : cue.line < 2 ? 'fidget' : 'idle', t: yes ? cue.yes : t, fps: yes ? 9 : 5, x: 213 + s.pan * 0.8, y, expr: himE, shadow: true })
    drawChar(g, { who: 'her', outfit: 'dress', anim: yes ? 'happy' : tuck ? 'tuck' : 'idle', t: yes ? cue.yes + 0.2 : tuck ? (t > 16 ? t - 17 : t - 6) : t + 0.7, fps: yes ? 9 : tuck ? 6.3 : 5, x: 267 + s.pan * 0.8, y, flip: true, expr: herE, shadow: true })
    if (yes) heartBurst(g, cue.yes, 240, 204)
    petals(g, t, 0.25)
    streetFront(g, t, s.pan)
  },
}
