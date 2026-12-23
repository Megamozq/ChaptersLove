import { useEffect, useRef, useState } from 'react'
import { audio } from '../utils/audio'

/** Types text letter by letter; `finish` reveals the rest at once. */
export function useTypewriter(text: string, cps = 24, active = true) {
  const [n, setN] = useState(0)
  const timer = useRef(0)
  useEffect(() => {
    setN(0)
    if (!active) return
    let i = 0
    const id = (timer.current = window.setInterval(() => {
      i++
      setN(i)
      if (i % 2 === 0 && /\w/.test(text[i - 1] ?? '')) void audio.sfx('type', 0.16, 0.9 + (text.charCodeAt(i - 1) % 7) * 0.035)
      if (i >= text.length) window.clearInterval(id)
    }, 1000 / cps))
    return () => window.clearInterval(id)
  }, [text, cps, active])
  return { shown: text.slice(0, n), typing: active && n < text.length, finish: () => { window.clearInterval(timer.current); setN(text.length) } }
}
