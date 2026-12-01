// SM-05 §4. Capacities are measured in persons.
import { nonnegative } from './numeric.mjs'

export function physicalUrbanCapacity({ food, housing, water }) {
  return Math.min(...[food, housing, water].map(x => nonnegative(x, 'capacity')))
}
