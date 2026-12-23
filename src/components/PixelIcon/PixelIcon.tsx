/** Icons drawn as pixel grids, so no emoji or icon font is needed. */
const P: Record<string, string> = { '#': '#1b2f6c', b: '#5a95dd', l: '#8dc0f7', w: '#ffffff', y: '#ffd98a', o: '#f0b45c', t: '#9cd0ff', p: '#f5a9a0', c: 'currentColor' }
const ICONS = {
  heart: ['.##..##.', '#wl##lb#', '#wllllb#', '#llllbb#', '.#llbb#.', '..#lb#..', '...##...'],
  pleading: ['..######..', '.#yyyyyy#.', '#yyyyyyyy#', '#y##yy##y#', '#yw#yyw#y#', '#y##yy##y#', '#pyyyyyyp#', '#yyy##yyo#', '.#yyyyoo#.', '..######..'],
  soundOn: ['...cc..c..', '..ccc...c.', 'ccccc.c..c', 'ccccc..c.c', 'ccccc..c.c', 'ccccc.c..c', '..ccc...c.', '...cc..c..'],
  soundOff: ['...cc.....', '..ccc.....', 'ccccc.c..c', 'ccccc..cc.', 'ccccc..cc.', 'ccccc.c..c', '..ccc.....', '...cc.....'],
  full: ['ccc..ccc', 'c......c', 'c......c', '........', '........', 'c......c', 'c......c', 'ccc..ccc'],
  next: ['c...c...', 'cc..cc..', 'ccc.ccc.', 'cccccccc', 'ccc.ccc.', 'cc..cc..', 'c...c...'],
  flower: ['..ll.ww..', '.llllwww.', '.lbblwtl.', 'wwlybbll.', 'wwwyylll.', '.lllbbww.', '.llbllwww', '..ll.lww.'],
}
export type IconName = keyof typeof ICONS
export function PixelIcon({ name, size = 2, className }: { name: IconName; size?: number; className?: string }) {
  const g = ICONS[name]
  const w = Math.max(...g.map((r) => r.length))
  return (
    <svg className={className} width={w * size} height={g.length * size} viewBox={`0 0 ${w} ${g.length}`} shapeRendering="crispEdges" aria-hidden>
      {g.flatMap((r, y) => [...r].map((c, x) => (c === '.' ? null : <rect key={`${x}-${y}`} x={x} y={y} width={1} height={1} fill={P[c]} />)))}
    </svg>
  )
}
