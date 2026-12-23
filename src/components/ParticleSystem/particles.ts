import flowers from '../../data/flowers.json'
import { img } from '../../utils/assets'
import { TAU, mod, rnd } from '../../utils/math'

/** All particles are pure functions of time: nothing to allocate, nothing to leak. */
type G = CanvasRenderingContext2D
export let density = 1
export const setDensity = (d: number) => (density = d)
const count = (n: number) => Math.round(n * density)

export function rain(g: G, t: number, k: number, w = 480, h = 420, slant = 0.18) {
  if (k <= 0.01) return
  for (const [n, sp, len, a] of [[90, 330, 7, 0.28], [70, 450, 11, 0.45]] as const) {
    g.fillStyle = `rgba(190,215,255,${a})`
    const N = count(n * k)
    for (let i = 0; i < N; i++) {
      const y = mod(rnd(i, n) * (h + 40) + t * sp * (0.85 + rnd(i, 5) * 0.3), h + 40) - 20
      const x = mod(rnd(i, n + 1) * (w + 60) - y * slant, w + 60) - 30
      g.fillRect(Math.round(x), Math.round(y), 1, len)
    }
  }
}

/** splashes and rings where the drops land */
export function ripples(g: G, t: number, k: number, y0: number, y1: number, w = 480) {
  const N = count(46 * k)
  for (let i = 0; i < N; i++) {
    const T = 0.7 + rnd(i, 2) * 0.5
    const c = Math.floor(t / T + rnd(i))
    const p = mod(t / T + rnd(i), 1)
    const x = Math.round(rnd(i, c % 97) * w)
    const y = Math.round(y0 + rnd(i, (c % 89) + 40) ** 0.8 * (y1 - y0))
    const r = Math.round(1 + p * (3 + ((y - y0) / (y1 - y0)) * 5))
    g.fillStyle = `rgba(200,222,255,${(1 - p) * 0.55})`
    g.fillRect(x - r, y, Math.max(1, r - 1), 1)
    g.fillRect(x + 2, y, Math.max(1, r - 1), 1)
    if (p < 0.25) {
      g.fillRect(x - 1, y - 2, 1, 1)
      g.fillRect(x + 1, y - 3, 1, 1)
    }
  }
}

export function snow(g: G, t: number, k = 1, w = 480, h = 420, drift = 0) {
  for (const [n, sp, s, a] of [[80, 16, 1, 0.6], [55, 27, 2, 0.8], [18, 42, 3, 0.9]] as const) {
    g.fillStyle = `rgba(240,247,255,${a})`
    const N = count(n * k)
    for (let i = 0; i < N; i++) {
      const y = mod(rnd(i, s) * (h + 10) + t * sp * (0.8 + rnd(i, 9) * 0.4), h + 10) - 5
      const x = mod(rnd(i, s + 7) * w + Math.sin(t * 0.8 + i) * 7 - drift * s * 0.4, w)
      g.fillRect(Math.round(x), Math.round(y), s, s)
    }
  }
}

const FL = flowers.florets as number[][]
const WHITE = FL.filter((f) => f[4] === 3)
const BLUE = FL.filter((f) => f[4] !== 3)
export function floret(g: G, i: number, x: number, y: number, t: number, whiteness = -1) {
  const pool = whiteness < 0 ? FL : whiteness > 0.5 ? WHITE : BLUE
  const spin = Math.floor(t * 3 + i) % 2
  const base = Math.floor(rnd(i, 3) * (pool.length / 4)) * 4
  const f = pool[(base + spin * 2 + (rnd(i, 4) > 0.5 ? 1 : 0)) % pool.length]
  g.drawImage(img('flowers/hydrangeas'), f[0], f[1], 9, 9, Math.round(x) - 4, Math.round(y) - 4, 9, 9)
}
export function petals(g: G, t: number, k = 1, w = 480, h = 420, wind = 14, fall = 15, whiteness = -1) {
  const N = count(46 * k)
  for (let i = 0; i < N; i++) {
    const y = mod(rnd(i, 21) * (h + 20) + t * fall * (0.6 + rnd(i, 22) * 0.9), h + 20) - 10
    const x = mod(rnd(i, 23) * (w + 20) + t * wind * (0.5 + rnd(i, 24)) + Math.sin(t * 1.4 + i * 2) * 9, w + 20) - 10
    floret(g, i, x, y, t, whiteness)
  }
}

export function sparkles(g: G, t: number, n: number, box: [number, number, number, number], color = '255,236,186') {
  const N = count(n)
  for (let i = 0; i < N; i++) {
    const p = mod(t * (0.18 + rnd(i, 1) * 0.22) + rnd(i, 2), 1)
    const x = Math.round(box[0] + rnd(i, 3) * box[2] + Math.sin(t + i) * 3)
    const y = Math.round(box[1] + rnd(i, 4) * box[3] - p * 16)
    const a = Math.sin(p * Math.PI)
    g.fillStyle = `rgba(${color},${a * 0.9})`
    g.fillRect(x, y, 1, 1)
    if (a > 0.75 && i % 3 === 0) {
      g.fillRect(x - 1, y, 3, 1)
      g.fillRect(x, y - 1, 1, 3)
    }
  }
}

export function twinkle(g: G, t: number, n: number, h: number, salt = 0) {
  for (let i = 0; i < n; i++) {
    const a = Math.sin(t * (0.8 + rnd(i, 1 + salt) * 1.6) + i * 3)
    if (a < 0.35) continue
    const x = Math.round(rnd(i, 11 + salt) * 480)
    const y = Math.round(rnd(i, 12 + salt) ** 1.3 * h)
    g.fillStyle = `rgba(225,236,255,${a * 0.85})`
    g.fillRect(x, y, 1, 1)
    if (a > 0.92) {
      g.fillRect(x - 1, y, 3, 1)
      g.fillRect(x, y - 1, 1, 3)
    }
  }
}

const HEART = ['.##...##.', '####.####', '#########', '#########', '.#######.', '..#####..', '...###...', '....#....']
/** chunky blue heart, s = pixel size */
export function heart(g: G, x: number, y: number, s = 1, glow = 0, alpha = 1) {
  g.save()
  g.globalAlpha = alpha
  x = Math.round(x - 4.5 * s)
  y = Math.round(y - 4 * s)
  if (glow > 0)
    for (let r = 4; r > 0; r--) {
      g.fillStyle = `rgba(140,190,255,${0.09 * glow})`
      g.beginPath()
      g.arc(x + 4.5 * s, y + 4 * s, (5 + r * 2.6) * s, 0, TAU)
      g.fill()
    }
  HEART.forEach((row, j) =>
    [...row].forEach((c, i) => {
      if (c === '.') return
      const edge = !HEART[j - 1] || HEART[j - 1][i] !== '#' || row[i - 1] !== '#' || row[i + 1] !== '#' || HEART[j + 1]?.[i] !== '#'
      g.fillStyle = edge ? '#2f62ae' : i < 4 && j < 3 ? '#e8f2ff' : i + j > 9 ? '#5a95dd' : '#8dc0f7'
      g.fillRect(x + i * s, y + j * s, s, s)
    }),
  )
  g.restore()
}

/** blue hearts rising after a YES */
export function heartBurst(g: G, t: number, x: number, y: number) {
  if (t < 0 || t > 2.6) return
  for (let i = 0; i < 14; i++) {
    const p = (t - i * 0.05) / 1.7
    if (p < 0 || p > 1) continue
    const a = rnd(i, 6) * TAU
    heart(g, x + Math.cos(a) * 50 * Math.sqrt(p), y - p * 62 + Math.sin(a) * 18, i % 4 === 0 ? 2 : 1, 0, 1 - p)
  }
}

const F3: Record<string, string> = { A: '757555', B: '656565', C: '744447', D: '655556', E: '746447', H: '557555', I: '722227', L: '444447', M: '577555', N: '655555', O: '755557', P: '757444', S: '747117', T: '722222', U: '555557', V: '555552', W: '555775', Y: '552222', '+': '027200', '!': '222022', '0': '755557', '1': '262227', '2': '717447', '3': '717117', '4': '557111', '5': '747117', '6': '747557', '7': '711111', '8': '757557', '9': '757117', ' ': '000000', '-': '007000', '/': '112244', K: '566655', G: '745557', R: '757655', F: '746444' }
/** tiny 3x6 bitmap lettering for in-world labels */
export function label(g: G, s: string, x: number, y: number, color = '#fff', k = 1) {
  g.fillStyle = color
  ;[...s].forEach((c, n) =>
    [...(F3[c] ?? F3[' '])].forEach((d, r) => {
      for (let b = 0; b < 3; b++) if (+d & (4 >> b)) g.fillRect(Math.round(x) + (n * 4 + b) * k, Math.round(y) + r * k, k, k)
    }),
  )
}
