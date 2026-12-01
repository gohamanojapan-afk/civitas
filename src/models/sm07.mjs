// SM-07 §4. Revenues and costs use the same accounting unit and period.
import { finite, nonnegative } from './numeric.mjs'

export function stateOperatingBalance({ revenue, administration, security, services, debt }) {
  const costs = [administration, security, services, debt].map(cost => nonnegative(cost, 'cost'))
  return finite(costs.reduce((balance, cost) => balance - cost, nonnegative(revenue, 'revenue')), 'balance')
}
