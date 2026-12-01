// SM-06 §§13–14. All amounts use the same currency and integer accounting unit.
export function balanceSheetEquity(assets, liabilities) {
  if (typeof assets !== 'bigint' || typeof liabilities !== 'bigint' || assets < 0n || liabilities < 0n) {
    throw new RangeError('assets and liabilities must be nonnegative bigint amounts')
  }
  return assets - liabilities
}
