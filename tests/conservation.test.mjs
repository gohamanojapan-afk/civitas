import assert from 'node:assert/strict'
import { test } from 'node:test'
import { ConservationLedger } from '../src/engine/conservation.mjs'

function newLedger() {
  return new ConservationLedger({
    population: new Map([['a', 20], ['b', 5]]),
    food: new Map([['a', 100], ['b', 20]]),
    inTransit: new Map([['shipment', 0]]),
    reserves: new Map([['deposit', 40]]),
    accounts: new Map([['bank', { assets: 100n, liabilities: 70n, equity: 30n }]]),
  })
}

test('population transfers and food dispatch preserve totals with transit tracked separately', () => {
  const ledger = newLedger()
  ledger.commit('dispatch', [
    { kind: 'movePopulation', from: 'a', to: 'b', amount: 7 },
    { kind: 'dispatchFood', from: 'a', to: 'shipment', amount: 50 },
  ])
  let state = ledger.snapshot()
  assert.deepEqual([...state.population.values()], [13, 12])
  assert.deepEqual([...state.food.values()], [50, 20])
  assert.equal(state.inTransit.get('shipment'), 50)

  ledger.commit('arrival', [
    { kind: 'loseFoodInTransit', source: 'shipment', amount: 5 },
    { kind: 'deliverFood', from: 'shipment', to: 'b', amount: 45 },
  ])
  state = ledger.snapshot()
  assert.equal(state.food.get('b'), 65)
  assert.equal(state.inTransit.get('shipment'), 0)
  assert.equal([...state.food.values()].reduce((a, b) => a + b, 0), 115)
})

test('a failed later operation rolls back an otherwise valid transfer and permits a corrected retry', () => {
  const ledger = newLedger()
  const before = ledger.snapshot()
  const move = { kind: 'movePopulation', from: 'a', to: 'b', amount: 4 }
  assert.throws(() => ledger.commit('mixed', [move, { kind: 'extractResource', source: 'deposit', amount: 41 }]))
  assert.deepEqual(ledger.snapshot(), before)
  const mine = { kind: 'extractResource', source: 'deposit', amount: 40 }
  assert.deepEqual(ledger.commit('mixed', [move, mine]), { duplicate: false })
  assert.deepEqual(ledger.commit('mixed', [move, mine]), { duplicate: true })
  assert.throws(() => ledger.commit('mixed', [move]), /different/)
  assert.equal(ledger.snapshot().reserves.get('deposit'), 0)
  assert.equal(ledger.snapshot().population.get('a'), 16)
})

test('unbalanced accounting rejects all updates; a balanced sheet can use bigint amounts', () => {
  const ledger = newLedger()
  const before = ledger.snapshot()
  const dispatch = { kind: 'dispatchFood', from: 'a', to: 'shipment', amount: 5 }
  const bad = { kind: 'postBalanceSheet', account: 'bank', assets: 111n, liabilities: 80n, equity: 30n }
  assert.throws(() => ledger.commit('bank', [dispatch, bad]), /unbalanced/)
  assert.deepEqual(ledger.snapshot(), before)
  ledger.commit('bank', [{ ...bad, assets: 110n }])
  assert.deepEqual(ledger.snapshot().accounts.get('bank'), { assets: 110n, liabilities: 80n, equity: 30n })
})

test('self-transfer does not create population and still validates available population', () => {
  const ledger = newLedger()
  const operation = { kind: 'movePopulation', from: 'a', to: 'a', amount: 19 }
  ledger.commit('self', [operation])
  assert.equal(ledger.snapshot().population.get('a'), 20)
  assert.throws(() => ledger.commit('excess', [{ ...operation, amount: 21 }]), RangeError)
})

test('checkpoint restores committed state and duplicate-request protection independently', () => {
  const ledger = newLedger()
  const move = [{ kind: 'movePopulation', from: 'a', to: 'b', amount: 7 }]
  ledger.commit('move', move)
  const checkpoint = ledger.checkpoint()
  const restored = ConservationLedger.restore(checkpoint)
  assert.deepEqual(restored.snapshot(), ledger.snapshot())
  assert.deepEqual(restored.commit('move', move), { duplicate: true })
  assert.equal(restored.snapshot().population.get('a'), 13)

  checkpoint.state.population.set('a', 0)
  checkpoint.journal.push(checkpoint.journal[0])
  assert.equal(restored.snapshot().population.get('a'), 13)
  assert.throws(() => ConservationLedger.restore(checkpoint), /duplicate request/)
  assert.throws(() => ConservationLedger.restore({ version: 2, journal: [] }), /unsupported/)
})
