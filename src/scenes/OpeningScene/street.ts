import { layer, sway, tile } from '../kit'
import type { G } from '../types'
import { twinkle } from '../../components/ParticleSystem/particles'

export const STREET = ['street/sky', 'street/clouds', 'street/far', 'street/mid', 'street/ground', 'street/leaves', 'street/fg']
/** The neighbourhood: shared by the first and the last scene so it is truly the same place. */
export function streetBack(g: G, t: number, pan: number) {
  layer(g, 'street/sky')
  twinkle(g, t, 26, 190)
  g.save()
  g.globalAlpha = 0.85
  tile(g, 'street/clouds', t * 2.2 + 30 - pan * 0.1, 0, 540)
  g.restore()
  layer(g, 'street/far', pan * 0.25)
  layer(g, 'street/mid', pan * 0.5)
  layer(g, 'street/ground', pan * 0.8)
  sway(g, 'street/leaves', t, pan * 0.8, 1.5, 140, 290)
  // moths around the lamps
  g.fillStyle = '#fff3c9'
  for (const lx of [161, 319]) for (let i = 0; i < 3; i++) g.fillRect(Math.round(lx + pan * 0.8 + Math.sin(t * (2 + i) + i * 2) * 9), Math.round(190 + Math.cos(t * (2.6 + i * 0.7) + i) * 7), 1, 1)
}
export function streetFront(g: G, t: number, pan: number) {
  sway(g, 'street/fg', t * 0.8, pan * 1.9, 2.2, 0, 420)
}
