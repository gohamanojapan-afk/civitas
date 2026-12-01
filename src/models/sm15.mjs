// SM-15 §13. Research, learning, application and loss share a rate unit.
import { finite, nonnegative } from './numeric.mjs'

export function knowledgeChange({ research, transfer, spillover, loss }) {
  return finite(nonnegative(research, 'research') + nonnegative(transfer, 'transfer') +
    nonnegative(spillover, 'spillover') - nonnegative(loss, 'loss'), 'knowledge change')
}
