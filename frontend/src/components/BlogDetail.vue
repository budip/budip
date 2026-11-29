<template>
  <section class="page-shell article-shell">
    <RouterLink to="/blog" class="back-link">← All posts</RouterLink>

    <p v-if="loading" role="status">Loading post…</p>
    <article v-else-if="blogPost">
      <header class="article-heading">
        <time :datetime="blogPost.created_at">{{ formatDate(blogPost.created_at) }}</time>
        <h1 class="page-title">{{ blogPost.title }}</h1>
      </header>
      <div class="article-body" v-html="renderMarkdown(blogPost.content)"></div>
      <RouterLink :to="'/blog/' + blogPost.id + '/edit'" class="lab-button secondary">Edit post</RouterLink>
    </article>
    <p v-else role="alert">This blog post couldn’t be loaded.</p>
  </section>
</template>

<script setup>
import { ref, watch } from 'vue'
import { marked } from 'marked'
import DOMPurify from 'dompurify'

const props = defineProps({ id: { type: String, required: true } })
const blogPost = ref(null)
const loading = ref(true)
const dateFormat = new Intl.DateTimeFormat(undefined, { dateStyle: 'long' })

watch(() => props.id, async (id, _, onCleanup) => {
  const controller = new AbortController()
  onCleanup(() => controller.abort())
  loading.value = true
  blogPost.value = null
  try {
    const response = await fetch('/api/posts/' + id + '/', { signal: controller.signal })
    if (!response.ok) throw new Error('Unable to fetch post')
    const post = await response.json()
    if (!controller.signal.aborted) blogPost.value = post
  } catch {
    // The empty state covers an unavailable post.
  } finally {
    if (!controller.signal.aborted) loading.value = false
  }
}, { immediate: true })

function formatDate(dateString) {
  return dateFormat.format(new Date(dateString))
}

function renderMarkdown(content) {
  return DOMPurify.sanitize(marked.parse(content))
}
</script>

<style scoped>
.article-shell {
  max-width: 49rem;
}

.back-link {
  display: inline-block;
  margin-bottom: 1.1rem;
  font-weight: 650;
}

.article-heading {
  margin-bottom: 1.25rem;
  padding-bottom: 1rem;
  border-bottom: 1px solid var(--line);
}

time {
  display: block;
  margin-bottom: .6rem;
  color: var(--muted);
  font-size: .87rem;
}

.page-title {
  font-size: clamp(2.9rem, 7vw, 5.2rem);
  overflow-wrap: anywhere;
}

.article-body {
  margin-bottom: 1.5rem;
  font-size: clamp(1rem, 1.7vw, 1.12rem);
  line-height: 1.75;
  overflow-wrap: anywhere;
}

.article-body :deep(img) {
  max-width: 100%;
  height: auto;
}

.article-body :deep(pre),
.article-body :deep(code) {
  border-radius: .3rem;
  background: var(--wash);
  color: var(--ink);
}

.article-body :deep(pre) {
  overflow-x: auto;
  padding: 1rem;
}

.article-body :deep(code) {
  padding: .15em .3em;
}
</style>
