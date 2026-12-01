// SM-12 §8. Half-life and elapsed use the same time unit.
import { finite, nonnegative } from './numeric.mjs'

export function diplomaticMemoryAfter(memory, halfLife, elapsed) {
  finite(memory, 'memory')
  if (nonnegative(halfLife, 'half-life') === 0) throw new RangeError('half-life must be positive')
  return memory * 2 ** (-nonnegative(elapsed, 'elapsed') / halfLife)
}
