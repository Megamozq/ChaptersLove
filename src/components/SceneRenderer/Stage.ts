import gsap from 'gsap'
import { SCENES, TRANSITIONS } from '../../data/scenes'
import type { Cue, Env, Scene, SceneState } from '../../scenes/types'
import { bg, loadAll } from '../../utils/assets'
import { audio } from '../../utils/audio'
import { clamp } from '../../utils/math'
import { HydrangeaTransition } from '../HydrangeaTransition/engine'
import { setDensity } from '../ParticleSystem/particles'

export const WORLD_W = 480
export const WORLD_H = 420
const headFor = (s: string) => (s.endsWith('_winter') ? `${s.split('_')[0]}_head_hat` : s === 'her_grad' ? 'her_head_grad' : `${s.split('_')[0]}_head`)
export const sceneAssets = (id: string) => {
  const s = SCENES[id]
  return s ? [...s.layers.map(bg), ...s.sheets.flatMap((k) => [`characters/${k}`, `characters/${headFor(k)}`]), 'flowers/hydrangeas'] : []
}
const freshCue = (): Cue => ({ line: 0, talking: false, choice: false, yes: -1, no: -1, done: false })
const canvas = (w: number, h: number) => { const c = document.createElement('canvas'); c.width = w; c.height = h; return c }

/** Owns the one visible canvas. Scenes paint a 480x420 world at 1:1; the camera then
 *  scales a window of it to the screen, so every pixel on screen is the same size. */
export class Stage {
  scene?: Scene
  state: SceneState = { cam: { x: 240, y: 210, z: 1 } }
  cue: Cue = freshCue()
  t = 0
  onEnter?: (id: string) => void
  onEnd?: (id: string) => void
  paused = false
  private tl?: gsap.core.Timeline
  private world = canvas(WORLD_W, WORLD_H)
  private wg = this.world.getContext('2d')!
  private over = canvas(10, 10)
  private og = this.over.getContext('2d')!
  private g: CanvasRenderingContext2D
  private raf = 0
  private last = 0
  private base = 1
  private env: Env
  private trans?: { fx: HydrangeaTransition; p: number; to: string; ready: boolean; swapped: boolean }
  private ended = false
  private ro: ResizeObserver
  private seed = 1

  constructor(private el: HTMLCanvasElement) {
    this.g = el.getContext('2d', { alpha: false })!
    this.env = { cue: this.cue, portrait: false }
    this.ro = new ResizeObserver(() => this.resize())
    this.ro.observe(el.parentElement!)
    this.resize()
    this.raf = requestAnimationFrame(this.loop)
  }
  destroy() {
    cancelAnimationFrame(this.raf)
    this.ro.disconnect()
    this.tl?.kill()
  }
  private resize() {
    const box = this.el.parentElement!.getBoundingClientRect()
    if (!box.width || !box.height) return
    // cap the backing store: beyond ~1600px extra pixels only cost battery
    const dpr = Math.min(window.devicePixelRatio || 1, 1600 / Math.max(box.width, box.height), 3)
    const k = Math.max(dpr, 1)
    this.el.width = Math.round(box.width * k)
    this.el.height = Math.round(box.height * k)
    this.base = Math.max(this.el.width / WORLD_W, this.el.height / WORLD_H)
    this.over.width = Math.ceil(this.el.width / this.base)
    this.over.height = Math.ceil(this.el.height / this.base)
    this.env.portrait = box.height > box.width * 1.05
    setDensity(Math.min(box.width, box.height) < 500 ? 0.7 : 1)
    if (this.trans) this.trans.fx = new HydrangeaTransition(this.over.width, this.over.height, TRANSITIONS[this.trans.to], this.seed)
    if (this.scene) this.prepare(this.scene) // timelines depend on orientation
    if (this.paused) this.render()
  }
  private prepare(s: Scene) {
    this.tl?.kill()
    this.state = { cam: { x: 240, y: 210, z: 1 } }
    this.tl = gsap.timeline({ paused: true })
    s.init(this.state, this.tl, this.env)
    this.tl.time(this.t, true)
  }
  show(id: string) {
    const s = SCENES[id]
    this.scene = s
    this.t = 0
    this.ended = false
    this.cue = this.env.cue = freshCue()
    this.prepare(s)
    void audio.loop('music', `music/${s.music}`, 0.75)
    void audio.loop('amb', s.amb ? `sound-effects/${s.amb}` : null, s.ambVol ?? 0.4)
    this.onEnter?.(id)
  }
  go(id: string) {
    if (this.trans) return false
    const cfg = TRANSITIONS[id] ?? { variant: 'edges' }
    const tr = { fx: new HydrangeaTransition(this.over.width, this.over.height, cfg, ++this.seed), p: 0, to: id, ready: false, swapped: false }
    this.trans = tr
    void loadAll(sceneAssets(id)).then(() => (tr.ready = true))
    void audio.sfx('bloom', 0.5)
    return true
  }
  get busy() {
    return !!this.trans
  }
  get transitionProgress() {
    return this.trans?.p ?? -1
  }
  advance(dt: number) {
    if (this.scene) {
      this.t += dt
      if (this.cue.yes >= 0) this.cue.yes += dt
      if (this.cue.no >= 0) this.cue.no += dt
      this.tl?.time(Math.min(this.t, this.tl.duration()))
      if (!this.ended && this.scene.duration && this.t >= this.scene.duration) {
        this.ended = true
        this.onEnd?.(this.scene.id)
      }
    }
    const tr = this.trans
    if (tr) {
      tr.p += dt / tr.fx.cfg.duration
      // covered: wait under the flowers until the next scene has really loaded
      if (!tr.swapped && tr.p >= 0.5) {
        if (tr.ready) { tr.swapped = true; this.show(tr.to) } else tr.p = 0.5
      }
      if (tr.p >= 1) this.trans = undefined
    }
  }
  private loop = (ms: number) => {
    this.raf = requestAnimationFrame(this.loop)
    const dt = Math.min(0.1, (ms - this.last) / 1000 || 0)
    this.last = ms
    if (this.paused) return
    this.advance(dt)
    this.render()
  }
  render() {
    const { g, el, world, wg, base } = this
    if (!this.scene) return
    wg.setTransform(1, 0, 0, 1, 0, 0)
    wg.globalAlpha = 1
    wg.fillStyle = '#060b26'
    wg.fillRect(0, 0, WORLD_W, WORLD_H)
    wg.imageSmoothingEnabled = false
    this.scene.draw(wg, this.state, this.t, this.env)
    const { x, y, z } = this.state.cam
    const S = base * Math.max(1, z)
    const vw = el.width / S, vh = el.height / S
    // on wide, short screens lift the picture a little so faces clear the dialogue box
    const lift = this.env.portrait ? 0 : clamp((0.62 - el.height / el.width) * 60, 0, 14)
    const sx = clamp(x - vw / 2, 0, WORLD_W - vw)
    const sy = clamp(y + lift - vh / 2, 0, WORLD_H - vh)
    g.imageSmoothingEnabled = false
    g.drawImage(world, sx, sy, vw, vh, 0, 0, el.width, el.height)
    if (this.trans) {
      const o = this.og
      o.imageSmoothingEnabled = false
      o.clearRect(0, 0, this.over.width, this.over.height)
      this.trans.fx.render(o, this.trans.p, performance.now() / 1000)
      g.drawImage(this.over, 0, 0, this.over.width * base, this.over.height * base)
    }
  }
}
