// @vitest-environment happy-dom
globalThis.IS_REACT_ACT_ENVIRONMENT = true

import React, { act } from 'react'
import { createRoot } from 'react-dom/client'
import { afterEach, beforeEach, expect, it, vi } from 'vitest'
import Setup from './Setup.jsx'

const originalKey = '  invented credential value  '
const initialConfig = () => ({
  comfy_url: 'http://comfy.example', comfy_output_dir: 'studio/output', lora_dir: 'studio/loras',
  data_dir: 'studio/data', data_dir_resolved: 'studio/data',
  llm_url: 'https://assistant.example/v1', llm_model: 'text-model', llm_vision_model: 'vision-model',
  llm_key: originalKey, output_dir_ok: true, lora_dir_ok: true, llm_ok: true,
  checkpoints: { 'studio.safetensors': { steps: 12, cfg: 1.5 } },
  room_libraries: [{ name: 'Studio rooms', seed_file: 'studio/rooms.json', enabled: true, weight: 1 }],
})
const response = (body, status = 200) => ({
  ok: status < 400, status, statusText: status >= 400 ? 'Error' : 'OK', json: async () => structuredClone(body),
})
const deferred = () => {
  let resolve
  const promise = new Promise((done) => { resolve = done })
  return { resolve, promise }
}
let root, container, stored, calls, saveResult, detectResult, loadResult, textTestResult
const button = (name) => [...container.querySelectorAll('button')].find(el => (el.getAttribute('aria-label') || el.textContent).trim() === name)
const field = (name) => container.querySelector(`[name="${name}"]`)
async function drain() {
  await act(async () => { for (let i = 0; i < 24; i++) await Promise.resolve() })
}
async function mount() { await act(async () => root.render(<Setup />)); await drain() }
async function click(element) { expect(element).toBeTruthy(); await act(async () => element.click()); await drain() }
async function edit(name, value) {
  const element = field(name)
  await act(async () => {
    Object.getOwnPropertyDescriptor(window.HTMLInputElement.prototype, 'value').set.call(element, value)
    element.dispatchEvent(new Event('input', { bubbles: true }))
  })
}

beforeEach(() => {
  stored = initialConfig()
  calls = []
  saveResult = null
  detectResult = null
  loadResult = null
  textTestResult = null
  container = document.createElement('div')
  document.body.append(container)
  root = createRoot(container)
  vi.stubGlobal('fetch', vi.fn(async (path, init = {}) => {
    const method = init.method || 'GET'
    const body = init.body ? JSON.parse(init.body) : null
    calls.push({ path, method, body })
    if (method === 'GET' && path === '/api/config') return loadResult || response(stored)
    if (method === 'POST' && path === '/api/llm/models') return response({ url: body.url, models: [] })
    if (method === 'POST' && path === '/api/llm/test') return textTestResult || response({ reply: 'A short test completion.' })
    if (method === 'POST' && path === '/api/config/detect') return Array.isArray(detectResult)
      ? detectResult.shift() : detectResult || response({
        comfy_root: 'studio/comfy', comfy_output_dir: { exists: true, path: 'detected/output' },
        lora_dir: { exists: false, path: 'detected/loras' },
      })
    if (method === 'PATCH' && path === '/api/config') {
      if (saveResult) return saveResult
      stored = { ...stored, ...body }
      return response({ restart_required: false })
    }
    throw new Error(`Unexpected fixture request: ${method} ${path}`)
  }))
})
afterEach(async () => {
  await act(async () => root.unmount())
  container.remove()
  vi.unstubAllGlobals()
  vi.restoreAllMocks()
})

it('masks a loaded key by default and changes only visibility when toggled', async () => {
  await mount()
  const key = field('llm_key')
  expect(key.type).toBe('password')
  expect(key.value).toBe(originalKey)
  expect(container.textContent).not.toContain(originalKey)
  const toggle = button('Show API key')
  expect(toggle.type).toBe('button')
  expect(toggle.getAttribute('aria-controls')).toBe(key.id)
  expect(key.autocomplete).toBe('off')
  toggle.focus()
  const before = calls.length
  await click(toggle)
  expect(key.type).toBe('text')
  expect(key.value).toBe(originalKey)
  expect(document.activeElement).toBe(toggle)
  expect(button('Hide API key')).toBe(toggle)
  await click(toggle)
  expect(key.type).toBe('password')
  expect(calls).toHaveLength(before)
})

it('saves the unchanged raw key and complete configuration through the existing transport', async () => {
  const baseline = structuredClone(stored)
  await mount()
  await click(button('Save'))
  expect(calls.find(call => call.method === 'PATCH')).toEqual({
    method: 'PATCH', path: '/api/config', body: {
      comfy_url: baseline.comfy_url, comfy_output_dir: baseline.comfy_output_dir,
      lora_dir: baseline.lora_dir, data_dir: baseline.data_dir,
      llm_url: baseline.llm_url, llm_model: baseline.llm_model, llm_vision_model: baseline.llm_vision_model,
      llm_key: originalKey, checkpoints: baseline.checkpoints, room_libraries: baseline.room_libraries,
    },
  })
  expect(field('llm_key').type).toBe('password')
  expect(container.querySelector('.ui-form-footer [role="status"]').textContent).toBe('Saved.')
})

it('preserves edited key whitespace for discovery and saving, and allows explicit clearing', async () => {
  await mount()
  const edited = '  replacement fixture credential  '
  await edit('llm_key', edited)
  await click(button('Show API key'))
  await click(button('List its models'))
  expect(calls.filter(call => call.path === '/api/llm/models').at(-1).body)
    .toEqual({ url: stored.llm_url, key: edited })
  await click(button('Save'))
  expect(calls.filter(call => call.method === 'PATCH').at(-1).body.llm_key).toBe(edited)
  await edit('llm_key', '')
  await click(button('Save'))
  expect(calls.filter(call => call.method === 'PATCH').at(-1).body.llm_key).toBe('')
})

it('omits an absent room registry and preserves checkpoint settings on save', async () => {
  delete stored.room_libraries
  await mount()
  await click(button('Save'))
  const payload = calls.find(call => call.method === 'PATCH').body
  expect(payload).not.toHaveProperty('room_libraries')
  expect(payload.checkpoints).toEqual(initialConfig().checkpoints)
})

it('retains explicit Save activation instead of saving on implicit form submission', async () => {
  await mount()
  const event = new Event('submit', { bubbles: true, cancelable: true })
  await act(async () => container.querySelector('form').dispatchEvent(event))
  expect(event.defaultPrevented).toBe(true)
  expect(calls.some(call => call.method === 'PATCH')).toBe(false)
  expect(button('Save').type).toBe('button')
})

it('associates every editable field with a visible label and existing help text', async () => {
  await mount()
  const controls = [...container.querySelectorAll('input, select')]
  expect(controls).toHaveLength(8)
  for (const control of controls) {
    expect(container.querySelector(`label[for="${control.id}"]`)?.textContent).toBeTruthy()
    expect(control.name).toBeTruthy()
    expect(container.querySelector(`#${control.getAttribute('aria-describedby')}`)?.textContent).toBeTruthy()
  }
  expect([...container.querySelectorAll('h2')].map(el => el.textContent))
    .toEqual(['ComfyUI and storage', 'Prompt assistant', 'Current state'])
})

it('announces and focuses a save error without losing the entered masked key', async () => {
  await mount()
  await edit('llm_key', 'unsaved fixture credential')
  saveResult = response({ detail: 'Fixture: configuration could not be saved.' }, 500)
  await click(button('Save'))
  const error = container.querySelector('[role="alert"]')
  expect(error.textContent).toContain('configuration could not be saved')
  expect(document.activeElement).toBe(error)
  expect(field('llm_key').value).toBe('unsaved fixture credential')
  expect(field('llm_key').type).toBe('password')
  expect(button('Save').disabled).toBe(false)
})

it('blocks duplicate saves and announces progress while a save is pending', async () => {
  await mount()
  const pending = deferred()
  saveResult = pending.promise
  button('Save').focus()
  await click(button('Save'))
  expect(button('Saving…').getAttribute('aria-disabled')).toBe('true')
  expect(document.activeElement).toBe(button('Saving…'))
  expect(container.querySelector('.ui-form-footer [role="status"]').textContent).toContain('Saving')
  await click(button('Saving…'))
  expect(calls.filter(call => call.method === 'PATCH')).toHaveLength(1)
  await act(async () => pending.resolve(response({ restart_required: true })))
  await drain()
  expect(button('Save').getAttribute('aria-disabled')).toBe('false')
  expect(document.activeElement).toBe(button('Save'))
  expect(container.querySelector('.ui-form-footer [role="status"]').textContent).toContain('Restart the app')
})

it('shows an accessible loading state and a focused load failure', async () => {
  const pending = deferred()
  loadResult = pending.promise
  await mount()
  expect(container.querySelector('[role="status"]').textContent).toBe('Loading…')
  await act(async () => pending.resolve(response({ detail: 'Fixture: configuration unavailable.' }, 503)))
  await drain()
  expect(container.querySelector('[role="alert"]').textContent).toContain('configuration unavailable')
  expect(document.activeElement).toBe(container.querySelector('[role="alert"]'))
})

it('keeps detection as an explicit action and fills only folders that exist', async () => {
  await mount()
  expect(calls.some(call => call.path === '/api/config/detect')).toBe(false)
  const pending = deferred()
  detectResult = pending.promise
  button('Detect from ComfyUI').focus()
  await click(button('Detect from ComfyUI'))
  expect(button('Detecting…').getAttribute('aria-disabled')).toBe('true')
  expect(document.activeElement).toBe(button('Detecting…'))
  await click(button('Detecting…'))
  expect(calls.filter(call => call.path === '/api/config/detect')).toHaveLength(1)
  await act(async () => pending.resolve(response({
    comfy_root: 'studio/comfy', comfy_output_dir: { exists: true, path: 'detected/output' },
    lora_dir: { exists: false, path: 'detected/loras' },
  })))
  await drain()
  expect(field('comfy_output_dir').value).toBe('detected/output')
  expect(field('lora_dir').value).toBe('studio/loras')
  expect(field('llm_key').value).toBe(originalKey)
  expect(document.activeElement).toBe(button('Detect from ComfyUI'))
  expect(calls.some(call => call.method === 'PATCH')).toBe(false)
})

it('preserves fields edited while Detect is pending and applies untouched detected folders', async () => {
  const pending = deferred()
  detectResult = pending.promise
  await mount()
  await click(button('Detect from ComfyUI'))

  await edit('comfy_output_dir', 'manual/output')
  await edit('comfy_url', 'http://manual-comfy.example:8190')
  await edit('data_dir', 'manual/data')
  await act(async () => pending.resolve(response({
    comfy_root: 'studio/comfy', comfy_output_dir: { exists: true, path: 'detected/output' },
    lora_dir: { exists: true, path: 'detected/loras' },
  })))
  await drain()

  expect(field('comfy_output_dir').value).toBe('manual/output')
  expect(field('lora_dir').value).toBe('detected/loras')
  expect(field('comfy_url').value).toBe('http://manual-comfy.example:8190')
  expect(field('data_dir').value).toBe('manual/data')
  expect(calls.some(call => call.method === 'PATCH')).toBe(false)
})

it('ignores an older Detect response when consecutive requests resolve out of order', async () => {
  const first = deferred()
  const second = deferred()
  const third = deferred()
  detectResult = [first.promise, second.promise, third.promise]
  await mount()
  const detectButton = button('Detect from ComfyUI')

  await act(async () => {
    detectButton.click()
    detectButton.click()
  })
  expect(calls.filter(call => call.path === '/api/config/detect')).toHaveLength(2)

  await act(async () => second.resolve(response({
    comfy_root: 'studio/new-comfy', comfy_output_dir: { exists: true, path: 'detected/new-output' },
    lora_dir: { exists: true, path: 'detected/new-loras' },
  })))
  await drain()
  expect(field('comfy_output_dir').value).toBe('detected/new-output')
  expect(field('lora_dir').value).toBe('detected/new-loras')
  expect(button('Detect from ComfyUI')).toBeTruthy()

  await click(button('Detect from ComfyUI'))
  expect(calls.filter(call => call.path === '/api/config/detect')).toHaveLength(3)
  expect(button('Detecting…').getAttribute('aria-disabled')).toBe('true')
  await act(async () => first.resolve(response({
    comfy_root: 'studio/old-comfy', comfy_output_dir: { exists: true, path: 'detected/old-output' },
    lora_dir: { exists: true, path: 'detected/old-loras' },
  })))
  await drain()
  expect(field('comfy_output_dir').value).toBe('detected/new-output')
  expect(field('lora_dir').value).toBe('detected/new-loras')
  expect(button('Detecting…').getAttribute('aria-disabled')).toBe('true')
  expect(container.textContent).toContain('studio/new-comfy')

  await act(async () => third.resolve(response({
    comfy_root: 'studio/final-comfy', comfy_output_dir: { exists: true, path: 'detected/final-output' },
    lora_dir: { exists: true, path: 'detected/final-loras' },
  })))
  await drain()
  expect(field('comfy_output_dir').value).toBe('detected/final-output')
  expect(field('lora_dir').value).toBe('detected/final-loras')
  expect(container.textContent).toContain('studio/final-comfy')
  expect(container.textContent).not.toContain('studio/old-comfy')
  expect(container.textContent).not.toContain('studio/new-comfy')
  expect(calls.some(call => call.method === 'PATCH')).toBe(false)
})

it('clears a Detect error on explicit retry without losing edits or saving automatically', async () => {
  await mount()
  detectResult = response({ detail: 'Fixture: detection unavailable.' }, 503)
  await click(button('Detect from ComfyUI'))
  expect(container.querySelector('[role="alert"]').textContent).toContain('detection unavailable')

  await edit('data_dir', 'manual/retry-data')
  detectResult = response({
    comfy_root: 'studio/recovered-comfy', comfy_output_dir: { exists: true, path: 'detected/recovered-output' },
    lora_dir: { exists: false, path: 'detected/loras' },
  })
  await click(button('Detect from ComfyUI'))

  expect(container.querySelector('[role="alert"]')).toBeNull()
  expect(field('data_dir').value).toBe('manual/retry-data')
  expect(field('comfy_output_dir').value).toBe('detected/recovered-output')
  expect(button('Detect from ComfyUI')).toBeTruthy()
  expect(calls.some(call => call.method === 'PATCH')).toBe(false)
})

it('tests a manually entered local model with unsaved values and no discovery or save', async () => {
  stored.llm_url = ''
  stored.llm_model = ''
  stored.llm_key = ''
  await mount()
  await edit('llm_url', 'http://127.0.0.1:11434/v1')
  await edit('llm_model', 'manual-text-model')

  expect(button('Test text model').disabled).toBe(false)
  await click(button('Test text model'))

  expect(calls.filter(call => call.path === '/api/llm/test').at(-1)).toEqual({
    path: '/api/llm/test', method: 'POST',
    body: { url: 'http://127.0.0.1:11434/v1', model: 'manual-text-model', key: '' },
  })
  expect(calls.some(call => call.path === '/api/llm/models')).toBe(false)
  expect(calls.some(call => call.method === 'PATCH')).toBe(false)
  expect(field('llm_url').value).toBe('http://127.0.0.1:11434/v1')
  expect(field('llm_model').value).toBe('manual-text-model')
  expect(container.textContent).toContain('A short test completion.')
})

it('requires nonblank endpoint and text model before testing', async () => {
  stored.llm_url = ''
  stored.llm_model = ''
  stored.llm_key = ''
  await mount()
  expect(button('Test text model').disabled).toBe(true)

  await edit('llm_url', '   ')
  await edit('llm_model', 'manual-text-model')
  expect(button('Test text model').disabled).toBe(true)

  await edit('llm_url', 'http://127.0.0.1:11434/v1')
  await edit('llm_model', '   ')
  expect(button('Test text model').disabled).toBe(true)
  await edit('llm_model', 'manual-text-model')
  expect(button('Test text model').disabled).toBe(false)
  expect(calls.some(call => call.path === '/api/llm/test')).toBe(false)
})

it('announces pending progress, keeps fields editable, and shows a plain text reply', async () => {
  const pending = deferred()
  textTestResult = pending.promise
  await mount()
  const testButton = button('Test text model')
  testButton.focus()
  await click(testButton)

  expect(button('Testing…')).toBe(testButton)
  expect(testButton.disabled).toBe(false)
  expect(testButton.getAttribute('aria-disabled')).toBe('true')
  expect(document.activeElement).toBe(testButton)
  expect(container.querySelector('#setup-text-test-status').textContent).toContain('Testing the text model')
  for (const name of ['llm_url', 'llm_model', 'llm_key']) expect(field(name).disabled).toBe(false)
  await click(testButton)
  expect(calls.filter(call => call.path === '/api/llm/test')).toHaveLength(1)

  const tagShapedReply = '<img src=x onerror=alert(1)> A plain text reply.'
  await act(async () => pending.resolve(response({ reply: tagShapedReply })))
  await drain()
  expect(button('Test text model')).toBe(testButton)
  expect(container.textContent).toContain(tagShapedReply)
  expect(container.querySelector('[aria-labelledby="setup-assistant-title"] img')).toBeNull()
})

it('keeps a test failure beside its action and preserves the key value', async () => {
  textTestResult = response({ detail: 'Fixture: provider request failed.' }, 503)
  await mount()
  const replacementKey = '  typed fixture secret  '
  await edit('llm_key', replacementKey)
  await click(button('Test text model'))

  const assistant = container.querySelector('[aria-labelledby="setup-assistant-title"]')
  expect(assistant.querySelector('[role="alert"]').textContent).toContain('provider request failed')
  expect(container.querySelector('form > [role="alert"]')).toBeNull()
  expect(container.textContent).not.toContain(replacementKey)
  expect(field('llm_key').value).toBe(replacementKey)
  expect(field('llm_key').type).toBe('password')
  expect(calls.find(call => call.path === '/api/llm/test').body.key).toBe(replacementKey)
  expect(calls.some(call => call.method === 'PATCH')).toBe(false)
})

it('ignores a pending reply after the text model changes', async () => {
  const pending = deferred()
  textTestResult = pending.promise
  await mount()
  await click(button('Test text model'))
  expect(container.textContent).toContain('Testing the text model')

  await edit('llm_model', 'replacement-text-model')
  expect(field('llm_model').value).toBe('replacement-text-model')
  expect(container.textContent).not.toContain('Testing the text model')
  await act(async () => pending.resolve(response({ reply: 'Stale completion.' })))
  await drain()

  expect(container.textContent).not.toContain('Stale completion.')
  expect(calls.filter(call => call.path === '/api/llm/test')).toHaveLength(1)
})

it.each([
  ['endpoint', 'llm_url', 'https://changed.example/v1'],
  ['text model', 'llm_model', 'replacement-text-model'],
  ['API key', 'llm_key', 'replacement fixture key'],
])('clears a shown test reply when the %s changes', async (_label, name, value) => {
  await mount()
  await click(button('Test text model'))
  expect(container.textContent).toContain('A short test completion.')

  await edit(name, value)
  expect(container.textContent).not.toContain('A short test completion.')
  expect(calls.filter(call => call.path === '/api/llm/test')).toHaveLength(1)
})

it('clears a shown test reply when a provider is selected', async () => {
  stored.llm_key = ''
  await mount()
  await click(button('Test text model'))
  expect(container.textContent).toContain('A short test completion.')

  await click(button('On this machine'))
  expect(container.textContent).not.toContain('A short test completion.')
  expect(calls.filter(call => call.path === '/api/llm/test')).toHaveLength(1)
})

it('ignores a pending reply after an asynchronous config refresh changes test inputs', async () => {
  const pendingTest = deferred()
  const refreshedConfig = deferred()
  textTestResult = pendingTest.promise
  await mount()
  await click(button('Test text model'))

  loadResult = refreshedConfig.promise
  await click(button('Save'))
  await act(async () => refreshedConfig.resolve(response({
    ...stored, llm_url: 'https://refreshed.example/v1', llm_model: 'refreshed-text-model', llm_key: 'refreshed-key',
  })))
  await drain()
  expect(field('llm_url').value).toBe('https://refreshed.example/v1')
  expect(field('llm_model').value).toBe('refreshed-text-model')

  await act(async () => pendingTest.resolve(response({ reply: 'Stale completion after config refresh.' })))
  await drain()
  expect(container.textContent).not.toContain('Stale completion after config refresh.')
  expect(calls.filter(call => call.path === '/api/llm/test')).toHaveLength(1)
})
