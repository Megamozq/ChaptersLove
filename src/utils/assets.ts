/** Every image/sound is local. Globs give us final URLs; loading is explicit so progress is real. */
const png = import.meta.glob('../assets/**/*.png', { eager: true, query: '?url', import: 'default' }) as Record<string, string>
const mp3 = import.meta.glob('../assets/**/*.mp3', { eager: true, query: '?url', import: 'default' }) as Record<string, string>

const strip = (m: Record<string, string>, ext: string) =>
  Object.fromEntries(Object.entries(m).map(([k, v]) => [k.replace('../assets/', '').replace(ext, ''), v]))
const IMG = strip(png, '.png')
const SND = strip(mp3, '.mp3')

const cache = new Map<string, HTMLImageElement | HTMLCanvasElement>()
const pending = new Map<string, Promise<void>>()

/** Used if a picture cannot load: an empty transparent tile, so the scene keeps playing. */
function fallback(): HTMLCanvasElement {
  const c = document.createElement('canvas')
  c.width = 540
  c.height = 420
  return c
}

export function loadImage(name: string): Promise<void> {
  if (cache.has(name)) return Promise.resolve()
  let p = pending.get(name)
  if (!p) {
    p = new Promise<void>((done) => {
      const im = new Image()
      const fail = () => {
        console.warn(`Asset "${name}" unavailable, using fallback`)
        cache.set(name, fallback())
        done()
      }
      im.onload = () => {
        cache.set(name, im)
        done()
      }
      im.onerror = fail
      if (IMG[name]) im.src = IMG[name]
      else fail()
    })
    pending.set(name, p)
  }
  return p
}

export async function loadAll(names: string[], onProgress?: (f: number) => void) {
  let n = 0
  await Promise.all(names.map((a) => loadImage(a).then(() => onProgress?.(++n / names.length))))
}

const blank = document.createElement('canvas')
blank.width = blank.height = 1
export const img = (name: string) => cache.get(name) ?? blank
export const bg = (name: string) => `backgrounds/${name}`
export const soundUrl = (name: string) => SND[name] as string | undefined
