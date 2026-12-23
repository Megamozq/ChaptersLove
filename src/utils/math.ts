export const TAU = Math.PI * 2
export const clamp = (v: number, a = 0, b = 1) => Math.min(b, Math.max(a, v))
export const lerp = (a: number, b: number, t: number) => a + (b - a) * t
export const mod = (a: number, n: number) => ((a % n) + n) % n
/** 0..1 ramp between a and b, smoothed */
export const ramp = (t: number, a: number, b: number) => {
  const x = clamp((t - a) / (b - a))
  return x * x * (3 - 2 * x)
}
/** cheap stable pseudo-random number for index i */
export const rnd = (i: number, salt = 0) => {
  const x = Math.sin(i * 127.1 + salt * 311.7 + 74.7) * 43758.5453
  return x - Math.floor(x)
}
