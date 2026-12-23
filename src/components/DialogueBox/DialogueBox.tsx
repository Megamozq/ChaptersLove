import { useCallback, useEffect, useRef, useState, type ReactNode } from 'react'
import { motion } from 'framer-motion'
import type { Line } from '../../data/story'
import type { Expr } from '../../data/characters'
import { useTypewriter } from '../../hooks/useTypewriter'
import { Character } from '../Character/Character'

interface Props {
  lines: Line[]
  outfit: string
  expr?: Expr
  /** render the last line as the big question */
  bigLast?: boolean
  onLine?: (i: number) => void
  onTalking?: (b: boolean) => void
  onDone?: () => void
  children?: ReactNode
}

/** Click, tap, Space or Enter: first completes the line, then moves to the next. */
export function DialogueBox({ lines, outfit, expr, bigLast, onLine, onTalking, onDone, children }: Props) {
  const [i, setI] = useState(0)
  const line = lines[i]
  const { shown, typing, finish } = useTypewriter(line.text)
  const last = i === lines.length - 1
  const [started, setStarted] = useState(false)
  const cb = useRef({ onLine, onTalking, onDone })
  cb.current = { onLine, onTalking, onDone }
  const doneFor = useRef(-1)

  useEffect(() => { cb.current.onLine?.(i) }, [i])
  useEffect(() => { if (typing) setStarted(true) }, [typing])
  useEffect(() => { cb.current.onTalking?.(typing) }, [typing])
  const complete = started && !typing && shown.length === line.text.length
  useEffect(() => {
    if (!complete || doneFor.current === i) return
    const id = window.setTimeout(() => {
      doneFor.current = i
      if (last) cb.current.onDone?.()
      else setI((v) => (v === i ? v + 1 : v))
    }, (last && bigLast ? 0.25 : (line.pause ?? 1.4)) * 1000)
    return () => window.clearTimeout(id)
  }, [complete, i, last, bigLast, line.pause])

  const tap = useCallback(() => {
    if (typing) finish()
    else if (!last) setI((v) => (v === i ? v + 1 : v))
    else if (doneFor.current !== i) { doneFor.current = i; cb.current.onDone?.() }
  }, [typing, finish, last, i])
  useEffect(() => {
    const key = (e: KeyboardEvent) => {
      if ((e.key === ' ' || e.key === 'Enter') && !(e.target instanceof HTMLButtonElement) && !(e.target instanceof HTMLInputElement)) { e.preventDefault(); tap() }
    }
    window.addEventListener('keydown', key)
    return () => window.removeEventListener('keydown', key)
  }, [tap])

  return (
    <motion.div className="dialogue" initial={{ y: 40, opacity: 0 }} animate={{ y: 0, opacity: 1 }} exit={{ y: 30, opacity: 0 }} transition={{ duration: 0.45 }} onClick={tap}>
      <div className="panel">
        <Character outfit={outfit} talking={typing} expr={expr} />
        <div className="min-w-0 flex-1">
          {/* the hidden full line reserves the space, so the box never jumps */}
          <div className="grid">
            <p className={`words ${last && bigLast ? 'big' : ''} invisible`} aria-hidden>{line.text}</p>
            {last && bigLast ? <h1 className="words big" aria-label={line.text}>{shown}</h1> : <p className="words" aria-label={line.text}>{shown}</p>}
          </div>
        </div>
        {!typing && !last && <span className="more" aria-hidden />}
      </div>
      <span className="sr-only" aria-live="polite">{line.text}</span>
      {children}
    </motion.div>
  )
}
