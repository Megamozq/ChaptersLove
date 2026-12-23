import { useCallback, useEffect, useMemo, useRef, useState } from 'react'
import { AnimatePresence, motion } from 'framer-motion'
import { Caption } from './components/Caption/Caption'
import { ChoiceButtons } from './components/ChoiceButtons/ChoiceButtons'
import { DialogueBox } from './components/DialogueBox/DialogueBox'
import { LoadingScreen } from './components/LoadingScreen/LoadingScreen'
import { MusicController } from './components/MusicController/MusicController'
import { PixelIcon } from './components/PixelIcon/PixelIcon'
import { ProgressIndicator } from './components/ProgressIndicator/ProgressIndicator'
import { SceneRenderer } from './components/SceneRenderer/SceneRenderer'
import { sceneAssets, type Stage } from './components/SceneRenderer/Stage'
import { MEMORIES, NO_ROUTE, SCENES } from './data/scenes'
import { ENDING, ENDING_SUB, ENDING_TITLE, GOODNIGHT, NO_INTRO, NO_LINES, OPENING, QUESTION, REPLAY, UI, type Line } from './data/story'
import { loadAll } from './utils/assets'
import { audio } from './utils/audio'

const nextOf = (id: string) => MEMORIES[MEMORIES.indexOf(id) + 1]

export default function App() {
  const stage = useRef<Stage | null>(null)
  const [progress, setProgress] = useState(0)
  const [ready, setReady] = useState(false)
  const [begun, setBegun] = useState(false)
  const [id, setId] = useState('')
  const [visit, setVisit] = useState(0) // remounts dialogue each time a scene is entered
  const [speak, setSpeak] = useState(false)
  const [caption, setCaption] = useState(false)
  const [choice, setChoice] = useState(false)
  const [answered, setAnswered] = useState(false)
  const [finale, setFinale] = useState(0)
  const laps = useRef(0)
  const timers = useRef<number[]>([])
  const later = useCallback((f: () => void, s: number) => void timers.current.push(window.setTimeout(f, s * 1000)), [])
  const clearAll = () => { timers.current.forEach(clearTimeout); timers.current = [] }

  const go = useCallback((to: string) => {
    if (!stage.current?.go(to)) return
    clearAll()
    setSpeak(false); setCaption(false); setChoice(false)
  }, [])

  // real loading: the sprites of the loading screen first, then the first scene
  useEffect(() => {
    const first = ['characters/him_casual', 'characters/him_head', 'flowers/hydrangeas']
    const rest = sceneAssets('opening').filter((a) => !first.includes(a))
    const all = first.length + rest.length
    const t0 = performance.now()
    void (async () => {
      await loadAll(first, (f) => setProgress((f * first.length) / all))
      await loadAll(rest, (f) => setProgress((first.length + f * rest.length) / all))
      await document.fonts?.ready
      // let the flowers finish opening even on a very fast connection
      window.setTimeout(() => setReady(true), Math.max(0, 1900 - (performance.now() - t0)))
      void loadAll([...sceneAssets('waltz'), ...sceneAssets('no1')])
    })()
    return clearAll
  }, [])

  const onStage = useCallback((s: Stage) => {
    stage.current = s
    s.onEnter = (sid) => {
      clearAll()
      const sc = SCENES[sid]
      setId(sid); setVisit((v) => v + 1); setAnswered(false); setFinale(0); setSpeak(false); setChoice(false); setCaption(false)
      const talks = sid === 'opening' || sid === 'ending' || sid === 'goodnight' || sid.startsWith('no')
      if (talks) later(() => setSpeak(true), sid === 'opening' ? 2.4 : sid === 'ending' ? 5.6 : sid === 'goodnight' ? 2 : 3)
      if (sc.caption) { later(() => setCaption(true), sc.caption.from); later(() => setCaption(false), sc.caption.to) }
      // fetch what may come next while this scene plays
      const soon = nextOf(sid) ? [nextOf(sid)] : sid.startsWith('no') ? ['waltz', NO_ROUTE[(NO_ROUTE.indexOf(sid) + 1) % 8]] : []
      soon.forEach((n) => { void loadAll(sceneAssets(n)); audio.preload([`music/${SCENES[n].music}`, ...(SCENES[n].amb ? [`sound-effects/${SCENES[n].amb}`] : [])]) })
    }
    s.onEnd = (sid) => { const n = nextOf(sid); if (n) go(n) }
    ;(window as unknown as { __story?: unknown }).__story = { stage: s, audio } // handy for debugging and tests
  }, [go, later])

  const begin = () => {
    audio.unlock()
    void audio.sfx('click', 0.5)
    setBegun(true)
    stage.current?.show('opening')
  }
  const cue = () => stage.current!.cue
  const yes = () => {
    if (answered || stage.current?.busy) return
    setAnswered(true); setChoice(false)
    cue().yes = 0
    void audio.sfx('yes', 0.6)
    later(() => go('waltz'), 1.9)
  }
  const no = () => {
    if (answered || stage.current?.busy) return
    setAnswered(true); setChoice(false)
    cue().no = 0
    void audio.sfx('no', 0.45)
    const i = NO_ROUTE.indexOf(id)
    if (id === 'opening') laps.current = 0
    if (i === NO_ROUTE.length - 1) laps.current++
    later(() => go(NO_ROUTE[(i + 1) % NO_ROUTE.length]), 0.9)
  }
  const click = (f: () => void) => () => { void audio.sfx('click', 0.5); f() }

  const inNo = id.startsWith('no') && !id.startsWith('none')
  const lines: Line[] = useMemo(() => {
    if (id === 'opening') return [...OPENING, { text: QUESTION }]
    if (id === 'ending') return ENDING
    if (id === 'goodnight') return GOODNIGHT
    if (NO_LINES[id]) return id === 'no1' ? [{ text: NO_INTRO[laps.current % NO_INTRO.length], pause: 1.5 }, { text: NO_LINES[id] }] : [{ text: NO_LINES[id] }]
    return []
  }, [id, visit])
  const sc = SCENES[id]
  const isMemory = !!sc?.duration

  return (
    <main className="game">
      <SceneRenderer onReady={onStage} />
      {begun && <div className={`vignette ${isMemory ? 'film' : ''}`} aria-hidden />}
      {begun && inNo && <ProgressIndicator total={8} at={NO_ROUTE.indexOf(id)} label="Attempt" />}
      {begun && MEMORIES.includes(id) && <ProgressIndicator total={6} at={MEMORIES.indexOf(id)} label="Chapter" />}

      <AnimatePresence>
        {caption && sc?.caption && <Caption key={`c${visit}`} text={sc.caption.text} />}
      </AnimatePresence>
      <AnimatePresence>
        {speak && lines.length > 0 && finale === 0 && (
          <DialogueBox key={`d${visit}`} lines={lines} outfit={sc?.portrait ?? 'casual'} expr={answered && stage.current?.cue.yes !== -1 ? 'laugh' : sc?.portraitExpr} bigLast={id === 'opening' || inNo}
            onLine={(i) => { cue().line = i }} onTalking={(b) => { cue().talking = b }}
            onDone={() => {
              cue().done = true
              if (id === 'ending') { setFinale(1); later(() => setFinale(2), 3); later(() => setFinale(3), 4.8) }
              else if (id === 'goodnight') setFinale(4)
              else { cue().choice = true; setChoice(true) }
            }}>
            {choice && <ChoiceButtons onYes={yes} onNo={no} disabled={answered} onLeave={inNo ? click(() => go('goodnight')) : undefined} />}
          </DialogueBox>
        )}
      </AnimatePresence>

      {finale >= 1 && finale <= 3 && (
        <div className="finale">
          <motion.h1 initial={{ opacity: 0, y: 14 }} animate={{ opacity: 1, y: 0 }} transition={{ duration: 1.8 }}>{ENDING_TITLE}</motion.h1>
          <motion.p initial={{ opacity: 0 }} animate={{ opacity: finale >= 2 ? 1 : 0 }} transition={{ duration: 1.4 }}>{ENDING_SUB}</motion.p>
          <div className="h-16">{finale >= 3 && <motion.button initial={{ opacity: 0 }} animate={{ opacity: 1 }} className="px-btn yes" onClick={click(() => go('opening'))}>{REPLAY}</motion.button>}</div>
        </div>
      )}
      {finale === 4 && (
        <div className="finale low"><motion.button initial={{ opacity: 0 }} animate={{ opacity: 1 }} className="px-btn no" onClick={click(() => go('opening'))}>{UI.restart}</motion.button></div>
      )}

      {begun && isMemory && <button className="ctl skip" aria-label="Next memory" onClick={click(() => go(nextOf(id)))}>{UI.skip} <PixelIcon name="next" size={2} /></button>}
      {begun && <MusicController />}
      <AnimatePresence>{!begun && <LoadingScreen key="load" progress={progress} ready={ready} onBegin={begin} />}</AnimatePresence>
    </main>
  )
}
