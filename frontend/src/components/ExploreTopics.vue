<template>
  <section class="site-shell explore" :class="{ standalone }" aria-labelledby="explore-heading">
    <component :is="standalone ? 'h1' : 'h2'" id="explore-heading" class="section-heading">
      Explore the lab
    </component>
    <div class="destinations">
      <RouterLink v-for="destination in destinations" :key="destination.to" :to="destination.to" class="destination">
        <div>
          <component :is="standalone ? 'h2' : 'h3'">{{ destination.title }}</component>
          <p>{{ destination.description }}</p>
        </div>
        <span class="route-arrow" aria-hidden="true">↗</span>
      </RouterLink>
    </div>
  </section>
</template>

<script setup>
defineProps({ standalone: Boolean })

const destinations = [
  { to: '/ai', title: 'AI tools', description: 'Chat with a model or see how it describes a photo.' },
  { to: '/space', title: 'Space', description: 'See NASA’s Astronomy Picture of the Day and the story behind it.' },
  { to: '/blog', title: 'The blog', description: 'Notes on generative AI and rocket engineering.' },
]
</script>

<style scoped>
.explore {
  padding-block: clamp(1.25rem, 2.75vw, 2.25rem);
}

.explore.standalone {
  padding-top: clamp(1.5rem, 3.5vw, 2.75rem);
}

.destinations {
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: .7rem;
  margin-top: .85rem;
}

.destination {
  display: flex;
  align-items: start;
  justify-content: space-between;
  gap: .8rem;
  padding: clamp(.85rem, 2vw, 1.2rem);
  border: 1px solid var(--line);
  border-radius: .65rem;
  background: var(--paper);
  color: var(--ink);
  text-decoration: none;
  transition: border-color .2s, background-color .2s;
}

.destination:hover {
  border-color: var(--accent);
  background: var(--wash);
  color: var(--ink);
}

.destination h2,
.destination h3 {
  margin: 0 0 .35rem;
  font: 400 clamp(1.85rem, 3vw, 2.3rem)/1 var(--display);
}

.destination p {
  max-width: 19rem;
  margin: 0;
  color: var(--muted);
  font-size: .94rem;
}

.route-arrow {
  display: grid;
  width: 2rem;
  height: 2rem;
  flex: 0 0 2rem;
  place-items: center;
  border: 1px solid var(--line);
  border-radius: 50%;
  color: var(--accent);
  font-size: 1rem;
  line-height: 1;
}

@media (max-width: 46rem) {
  .destinations {
    grid-template-columns: 1fr;
  }
}
</style>
