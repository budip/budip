<template>
  <section class="page-shell">
    <header class="page-heading">
      <div>
        <h1 class="page-title">Space</h1>
        <p class="page-caption">NASA’s Astronomy Picture of the Day</p>
      </div>
    </header>

    <p v-if="loading" role="status">Loading today’s picture…</p>
    <article v-else-if="apod" class="panel space-article">
      <time :datetime="apod.date">{{ formatDate(apod.date) }}</time>
      <h2 class="section-heading">{{ apod.title }}</h2>

      <div class="space-media">
        <img v-if="apod.media_type === 'image'" :src="apod.url" :alt="apod.title" />
        <iframe v-else :src="apod.url" :title="apod.title" allowfullscreen></iframe>
      </div>

      <p class="space-explanation">{{ apod.explanation }}</p>
    </article>
    <p v-else role="alert">We couldn’t load today’s picture. Try refreshing the page.</p>
  </section>
</template>

<script setup>
import { onMounted, ref } from 'vue'

const apod = ref(null)
const loading = ref(true)
const dateFormat = new Intl.DateTimeFormat(undefined, { dateStyle: 'long', timeZone: 'UTC' })

onMounted(async () => {
  try {
    const apiBase = import.meta.env.VITE_API_BASE_URL || ''
    const response = await fetch(apiBase + '/space/apod/')
    if (!response.ok) throw new Error('Unable to fetch the picture of the day')
    const picture = await response.json()
    if (picture.url && picture.title) apod.value = picture
  } catch {
    apod.value = null
  } finally {
    loading.value = false
  }
})

function formatDate(dateString) {
  return dateFormat.format(new Date(dateString))
}
</script>

<style scoped>
.space-article time {
  display: block;
  margin-bottom: .5rem;
  color: var(--muted);
  font-size: .9rem;
}

.space-media {
  display: grid;
  justify-items: center;
  margin-block: 1rem;
  overflow: hidden;
  border-radius: .6rem;
  background: var(--media-background);
}

.space-media img {
  width: 100%;
  max-height: 38rem;
  object-fit: contain;
}

.space-media iframe {
  width: 100%;
  aspect-ratio: 16 / 9;
  border: 0;
}

.space-explanation {
  max-width: 68ch;
  margin: 0 auto;
  line-height: 1.75;
}
</style>
