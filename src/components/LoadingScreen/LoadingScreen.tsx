import { useEffect, useRef } from 'react'
import { motion } from 'framer-motion'
import flowers from '../../data/flowers.json'
import { LOADING_TEXT, SITE_NAME, UI } from '../../data/story'
import { img } from '../../utils/assets'
import { clamp, rnd } from '../../utils/math'
import { drawChar } from '../SpriteAnimation/sprites'
import { twinkle } from '../ParticleSystem/particles'

const HEADS = flowers.heads as number[][]
const W = 240, H = 150
/** The bouquet opens with the true share of files that have arrived. */
export function LoadingScreen({ progress, ready, onBegin }: { progress: number; ready: boolean; onBegin: () => void }) {
  const ref = useRef<HTMLCanvasElement>(null)
  const p = useRef(progress)
  p.current = progress
  useEffect(() => {
    const g = ref.current!.getContext('2d')!
    let raf = 0, eased = 0
    const loop = (ms: number) => {
      raf = requestAnimationFrame(loop)
      const t = ms / 1000
      eased += (p.current - eased) * 0.05
      g.clearRect(0, 0, W, H)
      g.imageSmoothingEnabled = false
      g.save(); g.translate(-120, 0); twinkle(g, t, 60, 130, 9); g.restore()
      const atlas = img('flowers/hydrangeas')
      const grow = (i: number, x: number, y: number, size: number) => {
        const q = clamp(eased * 1.35 - rnd(i, 3) * 0.32)
        if (q <= 0.02) return
        const pool = HEADS.filter((h) => h[4] === size)
        const h = pool[Math.floor(rnd(i, 5) * pool.length)]
        const w = Math.round(h[2] * q), lf = flowers.leaves[3 + (i % 3)] as number[]
        const sy = Math.round(y + Math.sin(t * 1.5 + i) * 0.8)
        g.drawImage(atlas, lf[0], lf[1], lf[2], lf[3], Math.round(x - lf[2] / 2 * q), sy + Math.round(w * 0.2), Math.round(lf[2] * q), Math.round(lf[3] * q))
        g.drawImage(atlas, h[0], h[1], h[2], h[3], Math.round(x - w / 2), sy - Math.round(w / 2), w, w)
      }
      for (let i = 0; i < 9; i++) grow(i, 16 + i * 26, 116 + (i % 2) * 4, 1 + (i % 2))
      drawChar(g, { who: 'him', outfit: 'casual', anim: 'walk', t, fps: 9, x: 24 + eased * 192, y: 122, expr: 'smile', shadow: true })
      for (let i = 0; i < 12; i++) grow(i + 20, 6 + i * 21, 130 + (i % 3) * 3, i % 3 === 0 ? 2 : 1)
    }
    raf = requestAnimationFrame(loop)
    return () => cancelAnimationFrame(raf)
  }, [])
  return (
    <motion.div className="loading" exit={{ opacity: 0 }} transition={{ duration: 1.1 }}>
      <h1>{SITE_NAME}</h1>
      <canvas ref={ref} width={W} height={H} aria-hidden />
      <p role="status">{LOADING_TEXT}</p>
      <div className="bar" role="progressbar" aria-label="Loading" aria-valuemin={0} aria-valuemax={100} aria-valuenow={Math.round(progress * 100)}><i style={{ width: `${progress * 100}%` }} /></div>
      <div className="h-14">
        {ready && <motion.button initial={{ opacity: 0, y: 8 }} animate={{ opacity: 1, y: 0 }} className="px-btn yes" onClick={onBegin} autoFocus>{UI.begin}</motion.button>}
      </div>
    </motion.div>
  )
}
