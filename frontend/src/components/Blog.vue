<template>
  <section class="page-shell">
    <header class="page-heading">
      <div>
        <h1 class="page-title">Blog</h1>
        <p class="page-caption">Notes on software, science, and the things I’m learning along the way.</p>
      </div>
      <RouterLink to="/blog/new" class="lab-button secondary">New post <span aria-hidden="true">+</span></RouterLink>
    </header>

    <p v-if="loading" role="status">Loading posts…</p>
    <p v-else-if="loadFailed" role="alert">Couldn’t load posts. Try refreshing the page.</p>
    <p v-else-if="!blogPosts.length">There are no posts yet.</p>
    <div v-else class="post-list">
      <article v-for="post in blogPosts" :key="post.id" class="post-row">
        <time :datetime="post.created_at">{{ formatDate(post.created_at) }}</time>
        <div class="post-copy">
          <h2>
            <RouterLink :to="{ path: '/blog/' + post.id }">{{ post.title }}</RouterLink>
          </h2>
          <div class="content-preview" v-html="renderMarkdown(post.content)"></div>
        </div>
      </article>
    </div>
  </section>
</template>

<script setup>
import { onMounted, ref } from 'vue'
import { marked } from 'marked'
import DOMPurify from 'dompurify'

const blogPosts = ref([])
const loading = ref(true)
const loadFailed = ref(false)

onMounted(async () => {
  try {
    const response = await fetch('/api/posts/')
    if (!response.ok) throw new Error('Unable to fetch posts')
    blogPosts.value = await response.json()
  } catch {
    loadFailed.value = true
  } finally {
    loading.value = false
  }
})

const dateFormat = new Intl.DateTimeFormat(undefined, { dateStyle: 'medium' })

function formatDate(dateString) {
  return dateFormat.format(new Date(dateString))
}

function renderMarkdown(text) {
  const excerpt = text.length > 200 ? text.slice(0, 200) + '…' : text
  return DOMPurify.sanitize(marked.parse(excerpt))
}
</script>

<style scoped>
.post-list {
  border-top: 1px solid var(--line);
}

.post-row {
  display: grid;
  grid-template-columns: minmax(7rem, 1fr) minmax(0, 4fr);
  gap: .5rem 1.55rem;
  padding-block: clamp(1rem, 2.25vw, 1.4rem);
  border-bottom: 1px solid var(--line);
}

time {
  padding-top: .25rem;
  color: var(--muted);
  font-size: .87rem;
}

h2 {
  margin: 0 0 .42rem;
  font: 400 clamp(2.1rem, 4vw, 2.85rem)/1.05 var(--display);
}

h2 a {
  color: var(--ink);
  text-decoration: none;
}

h2 a:hover {
  color: var(--accent);
  text-decoration: underline;
}

.content-preview {
  overflow-wrap: anywhere;
  color: var(--muted);
}

.content-preview :deep(h1),
.content-preview :deep(h2),
.content-preview :deep(h3),
.content-preview :deep(h4) {
  margin-block: .5rem .2rem;
  font-size: 1rem;
  font-weight: 650;
}

.content-preview :deep(> :last-child) {
  margin-bottom: 0;
}

.content-preview :deep(img) {
  max-width: 100%;
  max-height: 12rem;
  object-fit: contain;
}

@media (max-width: 36rem) {
  .post-row {
    grid-template-columns: 1fr;
  }
}
</style>
