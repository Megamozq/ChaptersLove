export type Who = 'him' | 'her'
export type HeadView = 'side' | 'front' | 'back'
export type Expr = 'neutral' | 'blink' | 'smile' | 'laugh' | 'blush' | 'talk' | 'sad' | 'nervous' | 'down' | 'lookback'

/** Wardrobe taken from the photographs. Sprites are baked by tools/bake_characters.py */
export const OUTFITS = {
  him: {
    casual: 'navy sweater, black trousers',
    grad: 'black jacket with silver cords, red tie, navy graduate sash',
    blazer: 'black double-breasted blazer, open white shirt',
    polo: 'black zip polo',
    knit: 'dark half-zip knit with a backpack',
    winter: 'black parka and black beanie',
    knight: 'silver armour with a small blue heart',
    space: 'white space suit',
  },
  her: {
    dress: 'burgundy dress with puffed sleeves',
    grad: 'white dress, burgundy-and-gold graduate sash, pearl earrings',
    tee: 'white T-shirt and jeans',
    shirt: 'white shirt, black tie, black trousers',
    winter: 'beige parka and grey beanie',
    hoodie: 'light grey hoodie',
  },
} as const
