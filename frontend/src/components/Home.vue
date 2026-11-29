<template>
  <HeroSection />
  <ExploreTopics />
  <section class="site-shell technology" aria-labelledby="technology-heading">
    <h2 id="technology-heading">Built with</h2>
    <ul role="list">
      <li v-for="tool in technologies" :key="tool.name">
        <span>{{ tool.name }}</span>
        <span v-if="tool.detail" class="detail">{{ tool.detail }}</span>
      </li>
    </ul>
  </section>
</template>

<script setup>
import HeroSection from './HeroSection.vue'
import ExploreTopics from './ExploreTopics.vue'

const technologies = [
  { name: 'Django' },
  { name: 'Vue', detail: '3' },
  { name: 'Vite', detail: '6' },
  { name: 'Python', detail: '3.11' },
  { name: 'PostgreSQL' },
  { name: 'REST', detail: 'API' },
  { name: 'OpenAI', detail: 'API' },
  { name: 'Docker' },
  { name: 'GitHub Actions', detail: 'CI/CD' },
  { name: 'AWS', detail: 'EC2' },
  { name: 'Kafka', detail: 'Demo' },
]
</script>

<style scoped>
.technology {
  display: flex;
  flex-wrap: wrap;
  align-items: baseline;
  gap: .5rem 1rem;
  padding-block: .85rem 1.25rem;
  border-top: 1px solid var(--line);
}

.technology h2 {
  margin: 0;
  color: var(--muted);
  font-size: .82rem;
  font-weight: 700;
}

.technology ul {
  display: flex;
  flex-wrap: wrap;
  gap: .4rem;
  margin: 0;
  padding: 0;
  list-style: none;
}

.technology li {
  display: inline-flex;
  overflow: hidden;
  border: 1px solid var(--line);
  border-radius: .32rem;
  background: var(--paper);
  color: var(--ink);
  font-size: .78rem;
  line-height: 1.55;
  white-space: nowrap;
}

.technology li span {
  padding: .16rem .48rem;
}

.technology .detail {
  background: var(--wash);
  color: var(--accent);
  font-weight: 650;
}
</style>
