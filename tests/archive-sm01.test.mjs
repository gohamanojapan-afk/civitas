import assert from 'node:assert/strict'
import { readFileSync } from 'node:fs'
import { test } from 'node:test'
import { createContext, runInContext } from 'node:vm'

const page = readFileSync(new URL('../index.html', import.meta.url), 'utf8')
const script = page.match(/<script>([\s\S]*?)<\/script>/)[1]

test('archive button handlers run the shared memory decay and save/restore it', () => {
  const elements = new Map()
  const storage = new Map()
  const context = createContext({
    document: {
      getElementById(id) {
        if (!elements.has(id)) {
          const element = { style: {}, checked: false, value: '', children: [] }
          if (id === 'map') {
            Object.defineProperty(element, 'innerHTML', {
              set(html) {
                this.children = Array.from(html.matchAll(/<button\b/g), () => ({ style: {} }))
              },
            })
          }
          elements.set(id, element)
        }
        return elements.get(id)
      },
    },
    localStorage: {
      getItem: key => storage.get(key) ?? null,
      setItem: (key, value) => storage.set(key, value),
    },
    alert() {},
    setInterval() {},
    clearInterval() {},
  })
  const execute = code => runInContext(code, context, { timeout: 10000 })
  const click = caption => {
    const button = Array.from(page.matchAll(/<button\b[^>]*onclick="([^"]+)"[^>]*>([^<]+)<\/button>/g))
      .find(([, , label]) => label === caption)
    assert.ok(button, caption)
    execute(button[1])
  }

  execute(script)
  const firstYear = execute('W.y')
  execute('W.h.integrationProbe = 100')
  click('+1年')
  assert.equal(execute('W.y'), firstYear + 1)
  assert.ok(Math.abs(execute('W.h.integrationProbe') - 99.4) < 1e-9)
  click('保存')
  click('+10年')
  assert.equal(execute('W.y'), firstYear + 11)
  assert.ok(Math.abs(execute('W.h.integrationProbe') - 100 * 0.994 ** 11) < 1e-8)
  click('読込')
  assert.equal(execute('W.y'), firstYear + 1)
  assert.ok(Math.abs(execute('W.h.integrationProbe') - 99.4) < 1e-9)
})
