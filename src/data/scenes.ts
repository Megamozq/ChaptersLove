import type { Scene } from '../scenes/types'
import type { TransitionConfig } from '../components/HydrangeaTransition/engine'
import { opening } from '../scenes/OpeningScene'
import { waltz } from '../scenes/GraduationWaltz'
import { distance } from '../scenes/LongDistance'
import { coffee } from '../scenes/CoffeeShop'
import { skating } from '../scenes/IceSkating'
import { umbrella } from '../scenes/UmbrellaWalk'
import { ending, goodnight } from '../scenes/EndingScene'
import { noScenes } from '../scenes/NoRoute'

export const SCENES: Record<string, Scene> = Object.fromEntries([opening, waltz, distance, coffee, skating, umbrella, ending, goodnight, ...noScenes].map((s) => [s.id, s]))
export const MEMORIES = ['waltz', 'distance', 'coffee', 'skating', 'umbrella', 'ending']
export const NO_ROUTE = noScenes.map((s) => s.id)

/** The hydrangea transition that opens INTO each scene. Same engine, different bouquet. */
export const TRANSITIONS: Record<string, TransitionConfig> = {
  opening: { variant: 'sky', duration: 4 },
  waltz: { variant: 'edges', duration: 6, flowerDensity: 1.25, petalDensity: 1.5 },
  distance: { variant: 'camera', duration: 5, cameraMove: 26 },
  coffee: { variant: 'bottom', duration: 5, petalDensity: 1.2, colors: [0, 1, 3, 1, 2, 3] },
  skating: { variant: 'foreground', duration: 5, colors: [3, 2, 1, 3, 2, 0] },
  umbrella: { variant: 'snowMorph', duration: 5.6, petalDensity: 1.6, colors: [3, 3, 2, 1, 2, 0] },
  ending: { variant: 'rainMorph', duration: 6.4, petalDensity: 1.8, flowerDensity: 1.2 },
  goodnight: { variant: 'sky', duration: 4 },
  no1: { variant: 'wave', duration: 3.4 },
  no2: { variant: 'bottom', duration: 3.2 },
  no3: { variant: 'camera', duration: 3.4 },
  no4: { variant: 'wave', direction: -1, duration: 3.2, colors: [3, 2, 1, 4] },
  no5: { variant: 'snowMorph', duration: 3.4, colors: [3, 2, 1] },
  no6: { variant: 'edges', duration: 3.2, colors: [0, 4, 1] },
  no7: { variant: 'foreground', duration: 3.6, petalDensity: 1.5 },
  no8: { variant: 'wave', duration: 3.2, colors: [1, 4, 0, 2] },
}
