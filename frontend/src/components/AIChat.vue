<template>
  <section aria-label="AI chat">
    <div ref="chatBox" class="messages" role="log" aria-label="Conversation">
      <div v-if="!messages.length && !pendingMessage" class="chat-start">
        <p>What would you like to explore?</p>
        <div class="starters" aria-label="Suggested prompts" role="group">
          <button
            v-for="starter in starters"
            :key="starter.label"
            type="button"
            :disabled="Boolean(prompt.trim())"
            @click="pickStarter(starter.prompt)"
          >
            {{ starter.label }}
          </button>
        </div>
      </div>
      <div v-for="(message, index) in messages" :key="index" class="message" :class="message.role">
        <div class="message-author">{{ message.role === 'user' ? 'You' : 'AI' }}</div>
        <div v-if="message.role === 'user'" class="user-text">{{ message.content }}</div>
        <div v-else class="message-text" v-html="renderReply(message.content)"></div>
      </div>
      <div v-if="pendingMessage" class="message user">
        <div class="message-author">You</div>
        <div class="user-text">{{ pendingMessage }}</div>
      </div>
      <p v-if="loading" class="reply-status">Thinking…</p>
    </div>

    <div v-if="error" class="chat-error">
      <p role="alert">{{ error }}</p>
      <div class="error-actions">
        <button type="button" class="lab-button secondary" @click="requestReply(pendingMessage)">Retry</button>
        <button type="button" class="lab-button secondary" :disabled="Boolean(prompt.trim())" @click="editMessage">
          Edit message
        </button>
      </div>
    </div>

    <form class="composer" @submit.prevent="sendPrompt">
      <label for="chat-prompt">Message</label>
      <div class="composer-entry">
        <textarea
          id="chat-prompt"
          ref="promptInput"
          v-model="prompt"
          class="field"
          rows="2"
          enterkeyhint="send"
          aria-describedby="chat-shortcuts"
          placeholder="Ask a question…"
          @keydown.enter="handleEnter"
        />
        <button type="submit" class="lab-button" :disabled="loading || !prompt.trim()">
          Send <span aria-hidden="true">↑</span>
        </button>
      </div>
      <p id="chat-shortcuts">Enter to send · Shift+Enter for a new line</p>
    </form>
  </section>
</template>

<script setup>
import { nextTick, ref } from 'vue'
import { marked } from 'marked'
import DOMPurify from 'dompurify'

const prompt = ref('')
const messages = ref([])
const pendingMessage = ref('')
const loading = ref(false)
const error = ref('')
const chatBox = ref(null)
const promptInput = ref(null)

const starters = [
  { label: 'Build an AI project', prompt: 'Suggest a small generative AI project I can build in a weekend.' },
  { label: 'Understand an orbit', prompt: 'Explain how a rocket gets into orbit in plain terms.' },
]

const serverErrors = {
  404: 'The chat endpoint is unavailable. Try again in a moment.',
  429: 'Chat is receiving too many requests. Wait a moment and retry.',
  502: 'The AI service couldn’t answer just now. Try again in a moment.',
  503: 'Chat is temporarily unavailable. Try again in a moment.',
  504: 'The chat server took too long to respond. Try again.',
}

function renderReply(content) {
  return DOMPurify.sanitize(marked.parse(content))
}

async function scrollToLatest() {
  await nextTick()
  if (chatBox.value) chatBox.value.scrollTop = chatBox.value.scrollHeight
}

function pickStarter(value) {
  prompt.value = value
  promptInput.value?.focus()
}

function handleEnter(event) {
  if (event.shiftKey || event.isComposing || event.keyCode === 229) return
  event.preventDefault()
  if (!event.repeat) sendPrompt()
}

function sendPrompt() {
  const content = prompt.value.trim()
  if (!content || loading.value) return
  prompt.value = ''
  requestReply(content)
}

function editMessage() {
  prompt.value = pendingMessage.value
  pendingMessage.value = ''
  error.value = ''
  promptInput.value?.focus()
}

async function requestReply(content) {
  if (loading.value) return
  pendingMessage.value = content
  loading.value = true
  error.value = ''
  promptInput.value?.focus()
  await scrollToLatest()

  try {
    const response = await fetch('/api/ai/chat/', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ prompt: content }),
      signal: AbortSignal.timeout?.(35_000),
    })
    if (!response.ok) {
      error.value = serverErrors[response.status] || 'Your message couldn’t be sent. Try again.'
      return
    }

    const data = await response.json().catch(() => null)
    if (typeof data?.response !== 'string' || !data.response.trim()) {
      error.value = 'Chat returned an unexpected reply. Try again.'
      return
    }

    messages.value.push({ role: 'user', content }, { role: 'ai', content: data.response })
    pendingMessage.value = ''
  } catch (failure) {
    error.value = failure.name === 'TimeoutError'
      ? 'The chat server took too long to respond. Try again.'
      : 'Couldn’t reach the chat server. Check your connection and retry.'
  } finally {
    loading.value = false
    await scrollToLatest()
  }
}
</script>

<style scoped>
.messages {
  display: flex;
  min-height: 9rem;
  max-height: 55vh;
  flex-direction: column;
  gap: .75rem;
  overflow: auto;
  padding: 1rem;
  border: 1px solid var(--line);
  border-radius: .6rem;
  background: var(--canvas);
}

.chat-start {
  display: grid;
  gap: .65rem;
  margin: auto;
  color: var(--ink);
  font-weight: 650;
  text-align: center;
}

.chat-start p {
  margin: 0;
}

.starters,
.error-actions {
  display: flex;
  flex-wrap: wrap;
  justify-content: center;
  gap: .45rem;
}

.starters button {
  min-height: 2.5rem;
  padding: .35rem .65rem;
  border: 1px solid var(--line);
  border-radius: .4rem;
  background: var(--paper);
  color: var(--accent);
  font-size: .82rem;
  cursor: pointer;
}

.starters button:hover:not(:disabled) {
  border-color: var(--accent);
}

.starters button:disabled {
  color: var(--muted);
  opacity: .7;
}

.message {
  max-width: min(42rem, 95%);
  align-self: flex-start;
  padding: .8rem 1rem;
  border: 1px solid var(--line);
  border-radius: .6rem;
  background: var(--paper);
  overflow-wrap: anywhere;
}

.message.user {
  align-self: flex-end;
  background: var(--wash);
}

.message-author,
.composer label {
  margin-bottom: .25rem;
  color: var(--muted);
  font-size: .8rem;
  font-weight: 700;
}

.user-text {
  white-space: pre-wrap;
}

.message-text :deep(> :last-child) {
  margin-bottom: 0;
}

.message-text :deep(pre) {
  max-width: 100%;
  overflow: auto;
}

.message-text :deep(img) {
  max-width: 100%;
}

.reply-status {
  margin: 0;
  padding: .15rem .2rem;
  color: var(--muted);
  font-size: .9rem;
}

.chat-error {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  justify-content: space-between;
  gap: .5rem .75rem;
  margin-top: .65rem;
  padding: .65rem .75rem;
  border: 1px solid var(--line);
  border-radius: .45rem;
  background: var(--wash);
  color: var(--error);
  font-size: .88rem;
}

.chat-error p,
.composer p {
  margin: 0;
}

.composer {
  display: grid;
  gap: .35rem;
  margin-top: .75rem;
}

.composer-entry {
  display: flex;
  align-items: flex-end;
  gap: .35rem;
  padding: .3rem;
  border: 1px solid var(--line);
  border-radius: .65rem;
  background: var(--paper);
}

.composer-entry:focus-within {
  border-color: var(--accent);
  box-shadow: 0 0 0 1px var(--accent);
}

.composer-entry textarea {
  min-width: 0;
  min-height: 2.75rem;
  max-height: 10rem;
  flex: 1;
  padding: .6rem .5rem;
  border: 0;
  background: transparent;
  line-height: 1.45;
  resize: none;
  field-sizing: content;
}

.composer-entry textarea:focus-visible {
  outline: none;
}

.composer p {
  padding-inline: .15rem;
  color: var(--muted);
  font-size: .78rem;
}

.composer-entry button {
  flex-shrink: 0;
  padding-inline: .8rem;
}
</style>
