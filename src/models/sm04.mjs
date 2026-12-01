// SM-04 §5. Each input is its available-to-required supply ratio.
import { finite, nonnegative } from './numeric.mjs'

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

export function reserveTarget(annualDemand, years) {
  return finite(nonnegative(annualDemand, 'annual demand') * nonnegative(years, 'reserve years'), 'reserve target')
}

export function storedFoodRemaining(initial, decayRate, time) {
  return nonnegative(initial, 'initial food') *
    Math.exp(-nonnegative(decayRate, 'decay rate') * nonnegative(time, 'elapsed time'))
}

export function grainDemand(baseDemand, price, basePrice, elasticityMagnitude) {
  nonnegative(baseDemand, 'base demand')
  nonnegative(elasticityMagnitude, 'elasticity magnitude')
  if (nonnegative(price, 'price') === 0 || nonnegative(basePrice, 'base price') === 0) {
    throw new RangeError('prices must be positive')
  }
  if (baseDemand === 0 || elasticityMagnitude === 0) return baseDemand
  return finite(baseDemand * Math.exp(-elasticityMagnitude * (Math.log(price) - Math.log(basePrice))), 'grain demand')
}
