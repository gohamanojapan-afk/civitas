// SM-16 §4. Time is expressed in years, phase in radians.
import { finite, nonnegative } from './numeric.mjs'

export function seasonalTemperatureOffset(amplitude, time, phase) {
  nonnegative(amplitude, 'amplitude')
  return amplitude * Math.cos(2 * Math.PI * (finite(time, 'time') % 1) - finite(phase, 'phase'))
}
