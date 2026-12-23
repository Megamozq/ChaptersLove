import { motion } from 'framer-motion'
import { UI } from '../../data/story'
import { PixelIcon } from '../PixelIcon/PixelIcon'

export function ChoiceButtons({ onYes, onNo, onLeave, disabled }: { onYes: () => void; onNo: () => void; onLeave?: () => void; disabled?: boolean }) {
  const pop = { initial: { scale: 0.7, opacity: 0 }, animate: { scale: 1, opacity: 1 }, whileHover: { y: -3 }, whileTap: { scale: 0.95, y: 2 } }
  return (
    <div className="choices" onClick={(e) => e.stopPropagation()}>
      <motion.button {...pop} transition={{ type: 'spring', stiffness: 420, damping: 20 }} className="px-btn yes" onClick={onYes} disabled={disabled}>
        {UI.yes} <PixelIcon name="heart" size={3} className="beat" />
      </motion.button>
      <motion.button {...pop} transition={{ type: 'spring', stiffness: 420, damping: 20, delay: 0.08 }} className="px-btn no" onClick={onNo} disabled={disabled}>
        {UI.no} <PixelIcon name="pleading" size={2.2} />
      </motion.button>
      {onLeave && <button className="leave" onClick={onLeave} disabled={disabled}>{UI.leave}</button>}
    </div>
  )
}
