import flowers from '../../data/flowers.json'
import { img } from '../../utils/assets'
import { TAU, clamp, lerp, rnd } from '../../utils/math'
import { density as deviceDensity, floret } from '../ParticleSystem/particles'

export type Variant = 'bottom' | 'edges' | 'sky' | 'wave' | 'camera' | 'foreground' | 'snowMorph' | 'rainMorph'
export interface TransitionConfig {
  variant: Variant
  /** seconds, start to finish */
  duration?: number
  /** 1 = left-to-right / upward, -1 = mirrored */
  direction?: 1 | -1
  flowerDensity?: number
  petalDensity?: number
  /** which hydrangea shades to use: 0 deep, 1 sky, 2 powder, 3 white, 4 lavender */
  colors?: number[]
  /** how far the flowers drift with the "camera", in pixels */
  cameraMove?: number
  speed?: number
}

interface Bloom { x: number; y: number; d: number; out: number; layer: number; head: number[]; leaf: number[]; s: number; i: number }
const HEADS = flowers.heads as number[][]
const LEAVES = flowers.leaves as number[][]
const back = (x: number) => 1 + 2.2 * (x - 1) ** 3 + 1.2 * (x - 1) ** 2

/** One engine, many bouquets. `render(p)` is a pure function of progress 0..1:
 *  0-.45 bloom and cover, .45-.55 fully covered (scene swaps), .55-1 part and reveal. */
export class HydrangeaTransition {
  private blooms: Bloom[] = []
  readonly cfg: Required<TransitionConfig>
  constructor(private w: number, private h: number, cfg: TransitionConfig, seed = 1) {
    this.cfg = { duration: 4.6, direction: 1, flowerDensity: 1, petalDensity: 1, colors: [0, 1, 2, 3, 1, 3, 2, 4], cameraMove: 18, speed: 1, ...cfg }
    this.build(seed)
  }
  private delay(u: number, v: number, i: number) {
    const { variant, direction } = this.cfg
    const j = rnd(i, 8) * 0.24
    const r = Math.hypot(u - 0.5, v - 0.5) / 0.707
    if (direction < 0) u = 1 - u
    switch (variant) {
      case 'bottom': return (1 - v) * 0.8 + Math.sin(u * 9) * 0.07 + j
      case 'sky': return v * 0.75 + Math.sin(u * 7 + 1) * 0.09 + j
      case 'rainMorph': return v * 0.55 + rnd(i, 14) * 0.45
      case 'wave': return u * 0.8 + Math.sin(v * 6) * 0.09 + j
      case 'camera': return (1 - r) * 0.72 + ((Math.atan2(v - 0.5, u - 0.5) + Math.PI) / TAU) * 0.22 + j * 0.6
      case 'foreground': return rnd(i, 14) * 0.62 + (1 - v) * 0.36
      case 'snowMorph': return rnd(i, 14) * 0.8 + (1 - r) * 0.18
      default: return (1 - Math.max(Math.abs(u - 0.5), Math.abs(v - 0.5)) * 2) * 0.8 + j
    }
  }
  private build(seed: number) {
    const { w, h, cfg } = this
    let i = seed * 1000
    const add = (x: number, y: number, size: number, layer: number, s: number) => {
      i++
      const col = cfg.colors[Math.floor(rnd(i, 1) * cfg.colors.length)]
      const pool = HEADS.filter((q) => q[4] === size && q[5] === col)
      const u = clamp(x / w), v = clamp(y / h)
      const d = clamp(this.delay(u, v, i))
      const out = cfg.variant === 'edges' || cfg.variant === 'camera' ? clamp(Math.hypot(u - 0.5, v - 0.5) / 0.707) : cfg.variant === 'wave' ? d : cfg.variant === 'bottom' ? clamp((1 - v) * 0.7 + rnd(i, 5) * 0.3) : clamp(v * 0.5 + rnd(i, 5) * 0.5)
      this.blooms.push({ x, y, d, out, layer, head: pool[i % pool.length], leaf: LEAVES[Math.min(7, 3 + (i % 5))], s, i })
    }
    const step = 27 / Math.sqrt(clamp(cfg.flowerDensity, 0.7, 1.5))
    for (let y = -6, r = 0; y < h + 22; y += step * 0.86, r++)
      for (let x = -8 + (r % 2) * step * 0.5; x < w + 18; x += step) add(x + (rnd(++i, 2) - 0.5) * 9, y + (rnd(i, 3) - 0.5) * 9, rnd(i, 4) > 0.45 ? 4 : 3, 1, 1)
    const extra = Math.round((w * h) / 900 * cfg.flowerDensity * deviceDensity)
    for (let k = 0; k < extra; k++) add(rnd(++i, 6) * w, rnd(i, 7) * h, k % 3, 0, 1)
    const front = Math.round((w * h) / 6200 * cfg.flowerDensity)
    for (let k = 0; k < front; k++) add(rnd(++i, 6) * w, rnd(i, 7) * h, 4, 2, 2)
    this.blooms.sort((a, b) => a.layer - b.layer || a.y - b.y)
  }
  render(g: CanvasRenderingContext2D, p: number, t: number) {
    const { w, h, cfg } = this
    const atlas = img('flowers/hydrangeas')
    const dir = cfg.direction
    const drift = Math.sin(p * Math.PI) * cfg.cameraMove
    const live = (b: Bloom) => {
      // small blossoms wake first, large foreground ones last
      const st = b.layer === 0 ? b.d * 0.24 : b.layer === 1 ? 0.05 + b.d * 0.24 : 0.1 + b.d * 0.26
      const a = clamp((p - st) / 0.15)
      const z = 0.56 + b.out * 0.26 - (b.layer === 2 ? 0.03 : 0)
      return [back(a) * (a > 0 ? 1 : 0), clamp((p - z) / 0.17)] as const
    }
    // backing leaves make sure the cover is complete
    const pos = this.blooms.map((b) => {
      const [grow, gone] = live(b)
      const s = grow * (1 - gone * 0.55)
      const par = 0.5 + b.layer * 0.7
      let ox = Math.sin(t * 1.3 + b.i) * 1.6, oy = Math.cos(t * 1.1 + b.i * 2) * 1.3
      const q = 1 - clamp(grow), e = gone * gone
      const dx = b.x / w - 0.5, dy = b.y / h - 0.5
      switch (cfg.variant) {
        case 'bottom': oy += q * 60 - drift * par - e * h * 0.9; ox += e * 30 * Math.sin(b.i); break
        case 'sky': case 'rainMorph': oy += -q * 70 + drift * par + e * h * 0.95; ox += e * 24 * Math.sin(b.i); break
        case 'wave': ox += dir * (-q * 90 + drift * par + e * w * 1.05); oy += Math.sin(b.x * 0.03 + p * 8) * 6; break
        case 'camera': { const a = e * 1.1; ox += (dx * Math.cos(a) - dy * Math.sin(a) - dx) * w * 0.4 + dx * (e * w * 1.7 + drift * par); oy += (dx * Math.sin(a) + dy * Math.cos(a) - dy) * h * 0.4 + dy * (e * h * 1.7 + drift * par); break }
        case 'snowMorph': oy += -q * 40 + e * h * 0.8; ox += drift * par * 0.6 + e * 40 * Math.sin(b.i * 1.7); break
        default: ox += dx * (q * 90 + e * w * 1.6); oy += dy * (q * 90 + e * h * 1.6)
      }
      return { s, x: b.x + ox, y: b.y + oy, gone }
    })
    this.blooms.forEach((b, n) => {
      const o = pos[n]
      if (b.layer !== 1 || o.s <= 0.02) return
      g.fillStyle = b.i % 3 ? '#173a5c' : '#1f4f66'
      const r = (p > 0.4 && p < 0.57 ? 26 : b.head[2] * 0.38) * o.s
      g.fillRect(Math.round(o.x - r), Math.round(o.y - r * 0.7), Math.round(r * 2), Math.round(r * 1.4))
      g.fillRect(Math.round(o.x - r * 0.7), Math.round(o.y - r), Math.round(r * 1.4), Math.round(r * 2))
    })
    this.blooms.forEach((b, n) => {
      const o = pos[n]
      if (o.s <= 0.02) return
      if (b.layer > 0) {
        const lw = b.leaf[2] * o.s * b.s, lh = b.leaf[3] * o.s * b.s
        g.save()
        g.translate(Math.round(o.x), Math.round(o.y + 8 * o.s))
        if (b.i % 2) g.scale(-1, 1)
        g.drawImage(atlas, b.leaf[0], b.leaf[1], b.leaf[2], b.leaf[3], Math.round(12 * o.s * b.s), 0, Math.round(lw), Math.round(lh))
        g.restore()
      }
      const [sx, sy, sw, sh] = b.head
      const dw = Math.round(sw * o.s * b.s), dh = Math.round(sh * o.s * b.s)
      if (dw > 1) g.drawImage(atlas, sx, sy, sw, sh, Math.round(o.x - dw / 2), Math.round(o.y - dh / 2), dw, dh)
    })
    // loose petals ride in front the whole way through
    const N = Math.round(120 * cfg.petalDensity * deviceDensity * Math.min(1, Math.sin(p * Math.PI) * 1.8))
    for (let k = 0; k < N; k++) {
      const q = (rnd(k, 31) + p * (1.2 + rnd(k, 32)) * cfg.speed) % 1.15
      const wob = Math.sin(t * 2 + k) * 10
      let x = rnd(k, 33) * w + wob, y = rnd(k, 34) * h
      if (cfg.variant === 'wave') x = (dir > 0 ? q : 1 - q) * (w + 40) - 20
      else if (cfg.variant === 'bottom') y = h * (1.05 - q)
      else if (cfg.variant === 'edges' || cfg.variant === 'camera') { const a = rnd(k, 35) * TAU + p * 2, r = lerp(0.75, 0.1, q); x = w / 2 + Math.cos(a) * w * r; y = h / 2 + Math.sin(a) * h * r }
      else y = h * (q - 0.05)
      if (cfg.variant === 'snowMorph' || cfg.variant === 'rainMorph') {
        const k2 = clamp(p * 3.4 - rnd(k, 36) * 0.6) // raw flake or drop -> white petal -> blue petal
        if (k2 < 0.3) { g.fillStyle = '#f0f7ff'; g.fillRect(Math.round(x), Math.round(y), cfg.variant === 'snowMorph' ? 2 : 1, cfg.variant === 'snowMorph' ? 2 : 8); continue }
        floret(g, k, x, y, t, k2 < 0.75 ? 1 : 0)
      } else floret(g, k, x, y, t)
    }
  }
}
