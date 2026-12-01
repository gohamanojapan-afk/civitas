// SM-04 §5. Each input is its available-to-required supply ratio.
import { nonnegative } from './numeric.mjs'

export function agriculturalInputFactor({ labor, water, seed, energy, materials }) {
  return Math.min(1, ...[labor, water, seed, energy, materials].map(x => nonnegative(x, 'supply ratio')))
}

// SM-04 §6. The rate is per unit of input.
export function diminishingInputEfficiency(input, rate) {
  nonnegative(input, 'input')
  nonnegative(rate, 'rate')
  return input === 0 || rate === 0 ? 0 : -Math.expm1(-rate * input)
}
