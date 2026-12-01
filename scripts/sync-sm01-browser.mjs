import { readFile, writeFile } from 'node:fs/promises'

const htmlPath = new URL('../index.html', import.meta.url)
const modulePath = new URL('../src/models/sm01.mjs', import.meta.url)
const start = '/* BEGIN GENERATED SM-01 */'
const end = '/* END GENERATED SM-01 */'
const html = await readFile(htmlPath, 'utf8')
const moduleText = await readFile(modulePath, 'utf8')
const classicCode = moduleText.replace(/^export (?=function )/gm, '')
const block = `${start}\n${classicCode}${end}`

const existingStart = html.indexOf(start)
const existingEnd = html.indexOf(end)
if (existingStart < 0 || existingEnd < existingStart) {
  throw new Error('Missing or invalid SM-01 markers in index.html')
}
const updated = html.slice(0, existingStart) + block + html.slice(existingEnd + end.length)
if (process.argv.includes('--check')) {
  if (updated !== html) throw new Error('Browser SM-01 code is out of sync')
} else if (updated !== html) {
  await writeFile(htmlPath, updated)
}
