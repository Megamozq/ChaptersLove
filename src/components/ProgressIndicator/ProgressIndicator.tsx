import { PixelIcon } from '../PixelIcon/PixelIcon'
/** One small hydrangea opens for each chapter reached. */
export function ProgressIndicator({ total, at, label }: { total: number; at: number; label: string }) {
  return (
    <div className="progress" role="img" aria-label={`${label} ${at + 1} of ${total}`}>
      {Array.from({ length: total }, (_, i) => (
        <span key={i} className={i === at ? 'on now' : i < at ? 'on' : ''}>{i <= at ? <PixelIcon name="flower" size={i === at ? 1.8 : 1.4} /> : <i />}</span>
      ))}
    </div>
  )
}
