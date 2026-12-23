/** All words in the story live here. Edit freely. */
export interface Line {
  text: string
  /** seconds to rest after the line is typed */
  pause?: number
}

export const SITE_NAME = 'ChaptersLove'
export const LOADING_TEXT = 'Preparing our little story...'

export const OPENING: Line[] = [
  { text: 'Hey...', pause: 1.3 },
  { text: "I've been wanting to tell you something.", pause: 1.5 },
  { text: 'Every moment with you means more to me than you know.', pause: 1.8 },
  { text: "But there's one thing I still want to ask...", pause: 1.7 },
]
export const QUESTION = 'Can I be your boyfriend?'

export const CAPTIONS = {
  waltz: 'One dance. A thousand feelings.',
  distance: "Even when we're far apart, you're still close to me.",
  coffee: 'I could listen to you for hours.',
  skating: 'Every adventure is better with you.',
  umbrella: 'And wherever life takes us, I hope we keep walking together.',
}

export const ENDING: Line[] = [
  { text: 'Thank you for being part of my story.', pause: 2 },
  { text: 'And I hope...', pause: 1.6 },
  { text: 'That we have many more chapters ahead.', pause: 2.2 },
]
export const ENDING_TITLE = 'Our story is just beginning.'
export const ENDING_SUB = 'TO BE CONTINUED...'
export const REPLAY = 'START OUR NEXT CHAPTER'

/** Said once at the start of each lap through the NO route. */
export const NO_INTRO = ['Okay... but what if I ask again?', "I'm back. With the same ideas, but more confidence.", 'Lap three. I packed snacks this time.']
export const NO_LINES: Record<string, string> = {
  no1: 'What if I bring you flowers?',
  no2: 'What if I become your knight?',
  no3: 'What if I give you the whole universe?',
  no4: 'What if we watch sunsets together?',
  no5: 'What if we make more memories together?',
  no6: 'What if we become a team?',
  no7: 'What if I ask just one more time?',
  no8: 'What if this is our next adventure?',
}

/** The way out of the NO route: her answer is respected, no strings attached. */
export const GOODNIGHT: Line[] = [
  { text: "That's okay. Really.", pause: 1.6 },
  { text: 'Thank you for listening to me. Good night!', pause: 1.8 },
]
export const UI = { yes: 'YES', no: 'NO', leave: 'Leave it here', restart: 'Back to the beginning', begin: 'Tap to begin', skip: 'Next' }
