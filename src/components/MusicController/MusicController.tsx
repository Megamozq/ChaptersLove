import { useState } from 'react'
import { audio } from '../../utils/audio'
import { PixelIcon } from '../PixelIcon/PixelIcon'

export function MusicController() {
  const [muted, setMuted] = useState(audio.muted)
  const [vol, setVol] = useState(audio.volume)
  const canFull = typeof document !== 'undefined' && document.fullscreenEnabled
  const full = async () => {
    try {
      if (document.fullscreenElement) await document.exitFullscreen()
      else await document.documentElement.requestFullscreen()
    } catch { /* the browser said no; nothing to do */ }
  }
  return (
    <div className="controls">
      <input className="vol" type="range" id="volume" min={0} max={1} step={0.05} value={muted ? 0 : vol} aria-label="Volume"
        onChange={(e) => { const v = +e.target.value; setVol(v); audio.setVolume(v); const m = v === 0; setMuted(m); audio.setMuted(m) }} />
      <button className="ctl" aria-label={muted ? 'Turn sound on' : 'Turn sound off'} aria-pressed={muted}
        onClick={() => { audio.unlock(); const m = !muted; if (!m && vol === 0) { setVol(0.6); audio.setVolume(0.6) } setMuted(m); audio.setMuted(m) }}>
        <PixelIcon name={muted ? 'soundOff' : 'soundOn'} size={2} />
      </button>
      {canFull && <button className="ctl" aria-label="Full screen" onClick={full}><PixelIcon name="full" size={2} /></button>}
    </div>
  )
}
