import type { Expr } from '../data/characters'

export type G = CanvasRenderingContext2D
/** What the interface tells the scene, and vice versa */
export interface Cue {
  line: number
  talking: boolean
  choice: boolean
  /** seconds since she pressed YES / NO, or -1 */
  yes: number
  no: number
  done: boolean
}
export interface SceneState {
  cam: { x: number; y: number; z: number }
  [k: string]: any
}
export interface Env {
  cue: Cue
  portrait: boolean
}
export interface Scene {
  id: string
  /** pictures under assets/backgrounds */
  layers: string[]
  /** character sheets, e.g. him_casual */
  sheets: string[]
  music: string
  amb?: string
  ambVol?: number
  /** memories move on by themselves after this many seconds */
  duration?: number
  caption?: { text: string; from: number; to: number }
  portrait?: string
  portraitExpr?: Expr
  init(s: SceneState, tl: gsap.core.Timeline, env: Env): void
  draw(g: G, s: SceneState, t: number, env: Env): void
}
