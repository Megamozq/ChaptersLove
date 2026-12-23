import sheets from '../../data/sheets.json'
import { img } from '../../utils/assets'
import { TAU, mod, rnd } from '../../utils/math'
import type { Expr, HeadView, Who } from '../../data/characters'

type Anim = { row: number; n: number; a: number[][] }
const S = sheets.sheets as unknown as Record<string, Record<string, Anim>>
const [CW, CH] = sheets.cell
const [GX, GY] = sheets.ground
const [HW, HH] = sheets.head.cell
const [HX, HY] = sheets.head.anchor

export interface CharOpts {
  who: Who
  outfit: string
  anim: string
  /** scene time; picks the frame together with fps, unless `frame` is given */
  t: number
  fps?: number
  frame?: number
  loop?: boolean
  x: number
  y: number
  flip?: boolean
  expr?: Expr
  headView?: HeadView
  headFlip?: boolean
  shadow?: boolean | number
  part?: 'under' | 'over' | 'all'
  blink?: boolean
}

const styleOf = (who: Who, outfit: string) => (outfit === 'winter' ? '_hat' : who === 'her' && outfit === 'grad' ? '_grad' : '')
export const frameCount = (who: Who, outfit: string, anim: string) => S[`${who}_${outfit}`]?.[anim]?.n ?? 1

/** Draws one frame: body, then the expression head, then the near arm. */
export function drawChar(g: CanvasRenderingContext2D, o: CharOpts) {
  const key = `${o.who}_${o.outfit}`
  const an = S[key]?.[o.anim]
  if (!an) return
  const raw = Math.floor(o.frame ?? o.t * (o.fps ?? 7))
  const f = o.loop === false ? Math.min(an.n - 1, Math.max(0, raw)) : mod(raw, an.n)
  const sheet = img(`characters/${key}`)
  const x = Math.round(o.x)
  const y = Math.round(o.y)
  const part = o.part ?? 'all'
  if (o.shadow && part !== 'over') {
    const w = typeof o.shadow === 'number' ? o.shadow : 15
    g.fillStyle = 'rgba(6,10,34,.38)'
    g.fillRect(x - w + 2, y + 1, w * 2 - 2, 3)
    g.fillRect(x - w + 5, y, w * 2 - 8, 5)
  }
  g.save()
  g.translate(x, y)
  if (o.flip) g.scale(-1, 1)
  if (part !== 'over') {
    g.drawImage(sheet, f * CW, an.row * CH, CW, CH, -GX, -GY, CW, CH)
    const seed = o.who === 'him' ? 1.7 : 3.1
    let expr: Expr = o.expr ?? 'neutral'
    const bt = mod(o.t + seed, 3.4)
    if (o.blink !== false && (bt < 0.12 || (bt > 0.34 && bt < 0.42 && rnd(Math.floor((o.t + seed) / 3.4)) > 0.6)) && expr !== 'laugh') expr = 'blink'
    const vi = sheets.head.views.indexOf(o.headView ?? defaultView(o.anim))
    const sway = Math.round(Math.sin(o.t * 1.6 + seed) * 0.5 + Math.sin(o.t * 0.7) * 0.8)
    const si = Math.max(0, Math.min(2, sway + 1))
    const [ax, ay] = an.a[f]
    const hx = ax - HX - GX
    const hy = ay - HY - GY
    const head = img(`characters/${o.who}_head${styleOf(o.who, o.outfit)}`)
    const sx = sheets.head.exprs.indexOf(expr) * HW
    const sy = (vi * 3 + si) * HH
    if (o.headFlip) {
      g.save()
      g.translate(ax - GX + 1, 0)
      g.scale(-1, 1)
      g.drawImage(head, sx, sy, HW, HH, -HX, hy, HW, HH)
      g.restore()
    } else g.drawImage(head, sx, sy, HW, HH, hx, hy, HW, HH)
  }
  if (part !== 'under') g.drawImage(sheet, f * CW, (an.row + 1) * CH, CW, CH, -GX, -GY, CW, CH)
  g.restore()
}

const FRONT = new Set(['front', 'holdF', 'happy', 'bouquet', 'wfront'])
const BACK = new Set(['back', 'holdB', 'umbB', 'wback', 'play'])
const defaultView = (a: string): HeadView => (FRONT.has(a) ? 'front' : BACK.has(a) ? 'back' : 'side')

/** talking mouth: alternates open/closed */
export const talk = (t: number, rest: Expr = 'smile'): Expr => (Math.sin(t * TAU * 3.1) + Math.sin(t * 7.3) > 0.2 ? 'talk' : rest)
