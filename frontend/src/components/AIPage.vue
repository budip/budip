<template>
  <section class="page-shell">
    <header class="page-heading">
      <div>
        <h1 class="page-title">AI tools</h1>
        <p class="page-caption">Start a conversation or get a description of an image.</p>
      </div>
    </header>

    <div class="panel">
      <div class="tool-picker" role="group" aria-label="Choose an AI tool">
        <button type="button" :aria-pressed="selectedTab === 'chat'" @click="selectedTab = 'chat'">Chat</button>
        <button type="button" :aria-pressed="selectedTab === 'image'" @click="selectedTab = 'image'">Image analyzer</button>
      </div>
      <AIChat v-show="selectedTab === 'chat'" />
      <ImageAnalyzer v-show="selectedTab === 'image'" />
    </div>
  </section>
</template>

<script setup>
import { ref } from 'vue'
import AIChat from './AIChat.vue'
import ImageAnalyzer from './ImageAnalyzer.vue'

const selectedTab = ref('chat')
</script>

<style scoped>
.tool-picker {
  display: flex;
  flex-wrap: wrap;
  gap: .35rem;
  margin-bottom: .8rem;
}

.tool-picker button {
  min-height: 2.75rem;
  padding: .5rem .8rem;
  border: 1px solid transparent;
  border-radius: .38rem;
  background: transparent;
  color: var(--muted);
  font-weight: 650;
}

.tool-picker button:hover {
  color: var(--accent);
}

.tool-picker button[aria-pressed="true"] {
  border-color: var(--line);
  background: var(--wash);
  color: var(--ink);
}
</style>
