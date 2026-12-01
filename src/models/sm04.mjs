// SM-04 §5. Each input is its available-to-required supply ratio.
import { nonnegative } from './numeric.mjs'

export function agriculturalInputFactor({ labor, water, seed, energy, materials }) {
  return Math.min(1, ...[labor, water, seed, energy, materials].map(x => nonnegative(x, 'supply ratio')))
}
