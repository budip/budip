<template>
  <section class="page-shell">
    <header class="page-heading">
      <div>
        <h1 class="page-title">Console</h1>
        <p class="page-caption">Inspect the blog API and check Kafka status.</p>
      </div>
    </header>

    <div class="console-grid">
      <section class="panel">
        <h2 class="section-heading">Blog API</h2>
        <div class="console-actions">
          <button class="lab-button" type="button" :disabled="loading" @click="fetchApiData">
            {{ loading ? 'Loading…' : 'Refresh data' }}
          </button>
          <a href="/api/posts/" class="lab-button secondary" target="_blank" rel="noopener noreferrer">
            Open API <span aria-hidden="true">↗</span>
          </a>
        </div>
        <pre v-if="apiData" class="json-box">{{ formattedJson }}</pre>
      </section>

      <section class="panel">
        <h2 class="section-heading">Kafka</h2>
        <p v-if="!kafkaStatus" role="status">Checking status…</p>
        <template v-else-if="kafkaStatus.connected">
          <p class="status-line">Connected</p>
          <dl v-if="kafkaStatus.metrics">
            <dt>Broker</dt><dd>{{ kafkaStatus.metrics.broker }}</dd>
            <dt>Topics</dt><dd>{{ kafkaStatus.metrics.topic_count }}</dd>
            <dt>Partitions</dt><dd>{{ kafkaStatus.metrics.partition_count }}</dd>
          </dl>
          <ul v-if="kafkaStatus.topics?.length">
            <li v-for="topic in kafkaStatus.topics" :key="topic">{{ topic }}</li>
          </ul>
          <p v-else>No topics found.</p>
        </template>
        <p v-else class="status-line">{{ kafkaStatus.error || 'Kafka is unavailable.' }}</p>
      </section>
    </div>
  </section>
</template>

<script setup>
import { computed, onMounted, ref } from 'vue'
import axios from 'axios'

const kafkaStatus = ref(null)
const apiData = ref(null)
const loading = ref(false)

onMounted(async () => {
  try {
    const response = await axios.get('/api/kafka/status/')
    kafkaStatus.value = response.data
  } catch {
    kafkaStatus.value = { connected: false, error: 'Unable to check Kafka status.' }
  }
})

async function fetchApiData() {
  loading.value = true
  try {
    const response = await axios.get('/api/posts/')
    apiData.value = response.data
  } catch {
    apiData.value = { error: 'Failed to load data' }
  } finally {
    loading.value = false
  }
}

const formattedJson = computed(() => JSON.stringify(apiData.value, null, 2))
</script>

<style scoped>
.console-grid {
  display: grid;
  grid-template-columns: minmax(0, 1.65fr) minmax(0, 1fr);
  align-items: start;
  gap: .9rem;
}

.console-grid h2 {
  margin-bottom: .85rem;
  font-size: 2.75rem;
}

.console-actions {
  display: flex;
  flex-wrap: wrap;
  gap: .6rem;
}

.json-box {
  max-height: 24rem;
  margin: 1rem 0 0;
  overflow: auto;
  padding: .8rem;
  border: 1px solid var(--line);
  border-radius: .4rem;
  background: var(--canvas);
  white-space: pre-wrap;
  overflow-wrap: anywhere;
}

.status-line {
  margin: 0;
  color: var(--muted);
}

@media (max-width: 45rem) {
  .console-grid {
    grid-template-columns: 1fr;
  }
}
</style>
