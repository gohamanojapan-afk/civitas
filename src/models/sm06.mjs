// SM-06 §§13–14. All amounts use the same currency and integer accounting unit.
import { finite, nonnegative } from './numeric.mjs'
export function balanceSheetEquity(assets, liabilities) {
  if (typeof assets !== 'bigint' || typeof liabilities !== 'bigint' || assets < 0n || liabilities < 0n) {
    throw new RangeError('assets and liabilities must be nonnegative bigint amounts')
  }
  return assets - liabilities
}

export function debtRatioAfterPeriod(debtRatio, effectiveInterest, growth, primaryBalance) {
  nonnegative(debtRatio, 'debt ratio')
  finite(effectiveInterest, 'effective interest')
  finite(growth, 'growth')
  finite(primaryBalance, 'primary balance')
  if (effectiveInterest < -1 || growth <= -1) throw new RangeError('invalid interest or growth factor')
  return finite(((1 + effectiveInterest) / (1 + growth)) * debtRatio - primaryBalance, 'resulting debt ratio')
}
