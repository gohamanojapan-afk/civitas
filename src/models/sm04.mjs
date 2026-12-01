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

// SM-04 §21. Quantities use the same integer unit for one commodity.
export function foodAfterFlows({ stock, produced, imported, exported, consumed, discarded }) {
  const quantities = [stock, produced, imported, exported, consumed, discarded]
  if (quantities.some(value => !Number.isSafeInteger(value) || value < 0)) {
    throw new RangeError('food quantities must be nonnegative safe integers')
  }
  const [s, q, i, e, c, w] = quantities.map(BigInt)
  const result = s + q + i - e - c - w
  if (result < 0n || result > BigInt(Number.MAX_SAFE_INTEGER)) {
    throw new RangeError('resulting food stock outside representable range')
  }
  return Number(result)
}
