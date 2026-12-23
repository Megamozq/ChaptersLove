import { useEffect, useRef } from 'react'
import { Stage } from './Stage'

/** Mounts the stage once and hands it to the app. */
export function SceneRenderer({ onReady }: { onReady: (s: Stage) => void }) {
  const ref = useRef<HTMLCanvasElement>(null)
  const cb = useRef(onReady)
  cb.current = onReady
  useEffect(() => {
    const stage = new Stage(ref.current!)
    cb.current(stage)
    return () => stage.destroy()
  }, [])
  return (
    <div className="absolute inset-0">
      <canvas ref={ref} className="block h-full w-full" role="img" aria-label="Animated pixel-art scene" />
    </div>
  )
}
