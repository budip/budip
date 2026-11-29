<template>
  <section aria-label="Image analyzer">
    <p class="upload-intro">Get a caption, alt text, and a description for a photo. Images are sent to OpenAI for analysis.</p>

    <form class="upload-form" @submit.prevent="submitImage">
      <label for="analysis-image">Choose an image</label>
      <input id="analysis-image" class="field" type="file" accept="image/*" :disabled="loading" @change="onFileChange" />
      <button class="lab-button" type="submit" :disabled="!imageFile || loading">Analyze image</button>
    </form>

    <p v-if="loading" class="analysis-status" role="status">Analyzing your image…</p>
    <p v-else-if="errorMessage" class="analysis-status analysis-error" role="alert">{{ errorMessage }}</p>

    <div v-if="previewUrl" class="analysis-grid">
      <img :src="previewUrl" alt="Selected image preview" />
      <div v-if="analysis" class="analysis-result" role="status">
        <h2 class="section-heading">{{ analysis.title }}</h2>
        <dl>
          <template v-if="analysis.caption"><dt>Caption</dt><dd>{{ analysis.caption }}</dd></template>
          <template v-if="analysis.categories?.length"><dt>Categories</dt><dd>{{ analysis.categories.join(', ') }}</dd></template>
          <template v-if="analysis.alt_text"><dt>Alt text</dt><dd>{{ analysis.alt_text }}</dd></template>
          <template v-if="analysis.description"><dt>Description</dt><dd class="description">{{ analysis.description }}</dd></template>
        </dl>
        <div v-if="analysis.prices?.length">
          <h3>Example prices</h3>
          <ul>
            <li v-for="item in analysis.prices" :key="item.store">
              <a :href="item.url" target="_blank" rel="noopener noreferrer">{{ item.store }} · ${{ item.price }}</a>
            </li>
          </ul>
        </div>
      </div>
    </div>
  </section>
</template>

<script setup>
import { onBeforeUnmount, ref } from 'vue'
import axios from 'axios'

const imageFile = ref(null)
const previewUrl = ref('')
const analysis = ref(null)
const loading = ref(false)
const errorMessage = ref('')

function clearPreview() {
  if (previewUrl.value) URL.revokeObjectURL(previewUrl.value)
}

function onFileChange(event) {
  clearPreview()
  imageFile.value = event.target.files[0] || null
  previewUrl.value = imageFile.value ? URL.createObjectURL(imageFile.value) : ''
  analysis.value = null
  errorMessage.value = ''
}

onBeforeUnmount(clearPreview)

async function submitImage() {
  if (!imageFile.value || loading.value) return
  loading.value = true
  errorMessage.value = ''
  analysis.value = null

  const body = new FormData()
  body.append('image', imageFile.value)

  try {
    const response = await axios.post('/api/ai/analyze-image/', body, { timeout: 35_000 })
    if (typeof response.data?.title !== 'string' || !response.data.title.trim()) {
      errorMessage.value = 'The analyzer returned an unexpected result. Try again.'
      return
    }
    analysis.value = response.data
  } catch (error) {
    const serverMessage = error.response?.data?.error
    if (error.code === 'ECONNABORTED' || error.response?.status === 504) {
      errorMessage.value = 'Image analysis took too long. Try again.'
    } else if (error.response?.status === 413) {
      errorMessage.value = 'This image is too large to upload. Choose a smaller file.'
    } else if (!error.response) {
      errorMessage.value = 'Couldn’t reach the image analyzer. Check your connection and try again.'
    } else {
      errorMessage.value = typeof serverMessage === 'string' && serverMessage
        ? serverMessage
        : 'The image couldn’t be analyzed. Try again in a moment.'
    }
  } finally {
    loading.value = false
  }
}
</script>

<style scoped>
.upload-intro {
  max-width: 36rem;
  color: var(--muted);
}

.upload-form {
  display: grid;
  grid-template-columns: minmax(0, 1fr) auto;
  gap: .35rem .55rem;
}

.upload-form label {
  grid-column: 1 / -1;
  color: var(--muted);
  font-size: .9rem;
  font-weight: 700;
}

.upload-form input {
  min-width: 0;
  min-height: 2.75rem;
  padding: .35rem .5rem;
}

.upload-form input::file-selector-button {
  margin-right: .65rem;
  padding: .35rem .55rem;
  border: 0;
  border-radius: .25rem;
  background: var(--wash);
  color: var(--ink);
  font: inherit;
  font-weight: 650;
}

.analysis-status {
  margin: .85rem 0 0;
  color: var(--muted);
}

.analysis-error {
  color: var(--error);
}

.analysis-grid {
  display: grid;
  grid-template-columns: minmax(0, 1fr) minmax(0, 2fr);
  align-items: start;
  gap: 1.4rem;
  margin-top: 1.5rem;
}

.analysis-grid img {
  width: 100%;
  max-height: 19rem;
  border: 1px solid var(--line);
  border-radius: .6rem;
  background: var(--canvas);
  object-fit: contain;
}

.analysis-result h2 {
  margin-bottom: .9rem;
  font-size: 2.75rem;
}

.analysis-result h3 {
  font-size: 1.05rem;
}

.description {
  white-space: pre-line;
}

@media (max-width: 38rem) {
  .upload-form,
  .analysis-grid {
    grid-template-columns: 1fr;
  }
}
</style>
