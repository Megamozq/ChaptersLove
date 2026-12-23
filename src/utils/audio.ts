import { soundUrl } from './assets'

type Loop = { src: AudioBufferSourceNode; gain: GainNode; name: string }

/** Small mixer: crossfading music + ambience loops, one-shot effects, master volume.
 *  The context is only created after a tap/click, as browsers require. */
class AudioEngine {
  private ctx?: AudioContext
  private master?: GainNode
  private buffers = new Map<string, Promise<AudioBuffer | null>>()
  private loops: Record<'music' | 'amb', Loop | null> = { music: null, amb: null }
  private wanted: Record<'music' | 'amb', string | null> = { music: null, amb: null }
  muted = false
  volume = 0.7

  unlock() {
    if (this.ctx) return void this.ctx.resume().catch(() => {})
    try {
      this.ctx = new AudioContext()
      this.master = this.ctx.createGain()
      this.master.gain.value = this.muted ? 0 : this.volume
      this.master.connect(this.ctx.destination)
      document.addEventListener('visibilitychange', () => {
        if (document.hidden) this.ctx?.suspend().catch(() => {})
        else this.ctx?.resume().catch(() => {})
      })
      for (const n of ['type', 'click', 'bloom', 'yes', 'no']) void this.buffer(`sound-effects/${n}`)
    } catch {
      /* no audio support: the story simply plays silently */
    }
  }

  private buffer(name: string) {
    let p = this.buffers.get(name)
    if (!p) {
      p = this.fetchBuffer(name).catch(() => null)
      this.buffers.set(name, p)
    }
    return p
  }

  private async fetchBuffer(name: string): Promise<AudioBuffer | null> {
    const url = soundUrl(name)
    if (!url || !this.ctx) return null
    let data: ArrayBuffer
    if (url.startsWith('data:')) {
      const bin = atob(url.slice(url.indexOf(',') + 1))
      const u8 = new Uint8Array(bin.length)
      for (let i = 0; i < bin.length; i++) u8[i] = bin.charCodeAt(i)
      data = u8.buffer
    } else data = await (await fetch(url)).arrayBuffer()
    return this.ctx.decodeAudioData(data)
  }

  preload(names: string[]) {
    if (this.ctx) names.forEach((n) => void this.buffer(n))
  }

  async loop(ch: 'music' | 'amb', name: string | null, vol = 1, fade = 1.8) {
    if (this.wanted[ch] === name && (this.loops[ch] || !name)) return
    this.wanted[ch] = name
    const buf = name ? await this.buffer(name) : null
    if (this.wanted[ch] !== name || !this.ctx || !this.master) return
    const now = this.ctx.currentTime
    const old = this.loops[ch]
    if (old) {
      old.gain.gain.cancelScheduledValues(now)
      old.gain.gain.setTargetAtTime(0, now, fade / 3)
      old.src.stop(now + fade * 1.6)
      this.loops[ch] = null
    }
    if (!buf || !name) return
    const src = this.ctx.createBufferSource()
    const gain = this.ctx.createGain()
    src.buffer = buf
    src.loop = true
    gain.gain.value = 0
    gain.gain.setTargetAtTime(vol, now, fade / 3)
    src.connect(gain).connect(this.master)
    src.start()
    this.loops[ch] = { src, gain, name }
  }

  async sfx(name: string, vol = 0.6, rate = 1) {
    if (!this.ctx || !this.master || this.muted) return
    const buf = await this.buffer(`sound-effects/${name}`)
    if (!buf || !this.ctx || !this.master) return
    const s = this.ctx.createBufferSource()
    const g = this.ctx.createGain()
    s.buffer = buf
    s.playbackRate.value = rate
    g.gain.value = vol
    s.connect(g).connect(this.master)
    s.start()
  }

  setMuted(m: boolean) {
    this.muted = m
    this.apply()
  }
  setVolume(v: number) {
    this.volume = v
    this.apply()
  }
  private apply() {
    if (this.ctx && this.master) this.master.gain.setTargetAtTime(this.muted ? 0 : this.volume, this.ctx.currentTime, 0.05)
  }
  /** for tests */
  get state() {
    return { ctx: this.ctx?.state ?? 'none', music: this.loops.music?.name ?? null, amb: this.loops.amb?.name ?? null, gain: this.muted ? 0 : this.volume }
  }
}
export const audio = new AudioEngine()
