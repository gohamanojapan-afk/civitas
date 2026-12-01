// SM-01 §§13–14, 18. Rates and elapsed time must use the same time unit.

function requireNonnegativeFinite(value, name) {
  if (!Number.isFinite(value) || value < 0) {
    throw new RangeError(`${name} must be finite and nonnegative`)
  }
}

export function hazardProbability(rate, elapsed) {
  requireNonnegativeFinite(rate, 'rate')
  requireNonnegativeFinite(elapsed, 'elapsed')
  if (rate === 0 || elapsed === 0) return 0
  return -Math.expm1(-rate * elapsed)
}

export function competingHazardProbabilities(rates, elapsed) {
  requireNonnegativeFinite(elapsed, 'elapsed')
  const candidates = Array.from(rates)
  for (const rate of candidates) requireNonnegativeFinite(rate, 'rate')

  const largestRate = candidates.reduce((largest, rate) => Math.max(largest, rate), 0)
  if (largestRate === 0 || elapsed === 0) {
    return { none: 1, events: candidates.map(() => 0) }
  }

  // Scale the weights first so summing rates near MAX_VALUE does not overflow.
  const weights = candidates.map(rate => rate / largestRate)
  const totalWeight = weights.reduce((total, weight) => total + weight, 0)
  const exposure = (largestRate * elapsed) * totalWeight
  const probability = -Math.expm1(-exposure)
  return {
    none: Math.exp(-exposure),
    events: weights.map(weight => probability * (weight / totalWeight)),
  }
}

export function decayMemory(value, rate, elapsed) {
  if (!Number.isFinite(value)) throw new RangeError('value must be finite')
  requireNonnegativeFinite(rate, 'rate')
  requireNonnegativeFinite(elapsed, 'elapsed')
  return value * Math.exp(-rate * elapsed)
}

// This score is an event tendency. Its use as a hazard is model-specific.
export function eventTendency(score, threshold, sensitivity) {
  if (!Number.isFinite(score) || !Number.isFinite(threshold)) {
    throw new RangeError('score and threshold must be finite')
  }
  requireNonnegativeFinite(sensitivity, 'sensitivity')
  if (sensitivity === 0 || score === threshold) return 0.5
  const difference = score - threshold
  const scaled = Number.isFinite(difference)
    ? sensitivity * difference
    : sensitivity * score - sensitivity * threshold
  if (scaled >= 0) return 1 / (1 + Math.exp(-scaled))
  const exponential = Math.exp(scaled)
  return exponential / (1 + exponential)
}
