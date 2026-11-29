<template>
  <section class="hero">
    <div class="site-shell hero-inner">
      <div class="hero-copy">
        <p class="signature">Budi Prasetya Chen</p>
        <h1>AI &amp; Rocket<br /><em>Engineering.</em></h1>
        <p class="intro">
          I’m a software engineer working on <strong>generative AI in the spaceflight industry</strong>.
          I share hands-on AI experiments and break down how rockets are built, tested, and flown.
        </p>
        <div class="hero-actions">
          <RouterLink class="lab-button" to="/ai">
            Try AI tools <span aria-hidden="true">→</span>
          </RouterLink>
          <RouterLink class="lab-button secondary" to="/space">Explore space</RouterLink>
        </div>
      </div>
      <img
        class="hero-image"
        src="/images/rocket-launch.webp"
        alt="Illustration of a rocket lifting off at blue hour"
        fetchpriority="high"
      />
    </div>
  </section>
</template>

<style scoped>
.hero {
  border-bottom: 1px solid var(--line);
  background: var(--masthead);
  background-image: radial-gradient(
    ellipse at 88% 72%,
    color-mix(in srgb, var(--accent) 17%, transparent),
    transparent 65%
  );
}

.hero-inner {
  display: grid;
  grid-template-columns: minmax(0, 1fr) minmax(0, 1.05fr);
  align-items: center;
  gap: clamp(1.25rem, 2.7vw, 2.25rem);
  padding-block: clamp(1.5rem, 3vw, 2.5rem);
}

.signature {
  margin: 0 0 .65rem;
  color: var(--accent);
  font-size: .73rem;
  font-weight: 700;
  letter-spacing: .15em;
  text-transform: uppercase;
}

h1 {
  margin: 0;
  font-family: var(--display);
  font-size: clamp(3.1rem, 7vw, 6.5rem);
  font-weight: 400;
  letter-spacing: -.025em;
  line-height: .95;
}

h1 em {
  color: var(--accent);
  font-weight: 400;
}

.intro {
  max-width: 32rem;
  margin: 1rem 0 0;
  color: var(--muted);
  font-size: clamp(1rem, 1.3vw, 1.1rem);
}

.intro strong {
  color: var(--ink);
}

.hero-actions {
  display: flex;
  flex-wrap: wrap;
  gap: .5rem;
  margin-top: 1rem;
}

.hero-actions .lab-button:not(.secondary) {
  border-color: var(--accent);
  background: var(--accent);
}

.hero-actions .lab-button:not(.secondary):hover {
  border-color: var(--accent-hover);
  background: var(--accent-hover);
}

.hero-image {
  display: block;
  width: 100%;
  aspect-ratio: 3 / 2;
  border: 1px solid var(--line);
  border-radius: .85rem;
  background: var(--media-background);
  box-shadow: 0 1rem 2.5rem -1.5rem var(--media-background);
  object-fit: cover;
}

@media (max-width: 44rem) {
  .hero-inner {
    grid-template-columns: 1fr;
  }

  h1 {
    font-size: clamp(2.85rem, 13vw, 5rem);
  }
}
</style>
