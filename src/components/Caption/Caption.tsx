import { motion } from 'framer-motion'
export function Caption({ text }: { text: string }) {
  return (
    <motion.p className="caption" initial={{ opacity: 0, y: 10 }} animate={{ opacity: 1, y: 0 }} exit={{ opacity: 0, y: -6 }} transition={{ duration: 1.1 }}>
      <span>{text}</span>
    </motion.p>
  )
}
