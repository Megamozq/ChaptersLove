import { useEffect, useRef } from 'react'
import { drawChar, talk } from '../SpriteAnimation/sprites'
import type { Expr } from '../../data/characters'

/** Close-up portrait for the dialogue box, drawn from the very same sprites as the scene. */
export function Character({ outfit, talking, expr = 'smile' }: { outfit: string; talking: boolean; expr?: Expr }) {
  const ref = useRef<HTMLCanvasElement>(null)
  const live = useRef({ talking, expr })
  live.current = { talking, expr }
  useEffect(() => {
    const g = ref.current!.getContext('2d')!
    let raf = 0
    let last = -1
    const loop = (ms: number) => {
      raf = requestAnimationFrame(loop)
      const tick = Math.floor(ms / 100)
      if (tick === last) return
      last = tick
      g.clearRect(0, 0, 48, 48)
      const t = tick / 10
      drawChar(g, { who: 'him', outfit, anim: outfit === 'space' ? 'float' : 'idle', frame: 0, t, x: 23, y: outfit === 'space' ? 112 : 106, expr: live.current.talking ? talk(t, live.current.expr) : live.current.expr, headView: 'side' })
    }
    raf = requestAnimationFrame(loop)
    return () => cancelAnimationFrame(raf)
  }, [outfit])
  return <canvas ref={ref} width={48} height={48} className="portrait" aria-hidden />
}
