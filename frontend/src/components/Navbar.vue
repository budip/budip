<template>
  <header class="site-header" @keydown.esc="closeMenu">
    <div class="site-shell header-inner">
      <RouterLink class="wordmark" to="/" @click="menuOpen = false">
        <span class="wordmark-monogram" aria-hidden="true">BP</span>
        <span>Digital Lab</span>
      </RouterLink>
      <div class="header-controls">
        <button
          class="theme-switch"
          type="button"
          role="switch"
          aria-label="Dark mode"
          :aria-checked="darkMode"
          @click="toggleTheme"
        >
          <span class="switch-track" aria-hidden="true"></span>
          <span>Dark</span>
        </button>
        <button
          ref="menuToggle"
          class="menu-toggle"
          type="button"
          aria-controls="primary-nav"
          :aria-expanded="menuOpen"
          @click="menuOpen = !menuOpen"
        >
          {{ menuOpen ? 'Close' : 'Menu' }}
        </button>
      </div>
      <nav
        id="primary-nav"
        class="primary-nav"
        :class="{ open: menuOpen }"
        aria-label="Main navigation"
      >
        <RouterLink v-for="link in links" :key="link.to" :to="link.to" @click="menuOpen = false">
          {{ link.label }}
        </RouterLink>
      </nav>
    </div>
  </header>
</template>

<script setup>
import { ref } from 'vue'

const menuOpen = ref(false)
const menuToggle = ref(null)
const darkMode = ref(document.documentElement.dataset.theme === 'dark')
const links = [
  { to: '/', label: 'Home' },
  { to: '/ai', label: 'AI Tools' },
  { to: '/space', label: 'Space' },
  { to: '/blog', label: 'Blog' },
  { to: '/console', label: 'Console' },
  { to: '/about', label: 'About' },
]

function toggleTheme() {
  darkMode.value = !darkMode.value
  const theme = darkMode.value ? 'dark' : 'light'
  document.documentElement.dataset.theme = theme
  try {
    localStorage.setItem('digital-lab-theme', theme)
  } catch {
    // The current page still updates when storage is unavailable.
  }
}

function closeMenu() {
  if (!menuOpen.value) return
  menuOpen.value = false
  menuToggle.value?.focus()
}
</script>

<style scoped>
.site-header {
  border-bottom: 1px solid var(--line);
  background: var(--masthead);
}

.header-inner {
  display: flex;
  align-items: center;
  min-height: 3.65rem;
  gap: clamp(.65rem, 2vw, 1.5rem);
}

.wordmark {
  display: inline-flex;
  align-items: center;
  gap: .5rem;
  margin-inline-end: auto;
  color: var(--ink);
  font-size: 1rem;
  font-weight: 700;
  text-decoration: none;
  white-space: nowrap;
}

.wordmark:hover {
  color: var(--accent);
}

.wordmark-monogram {
  display: grid;
  width: 1.95rem;
  height: 1.95rem;
  place-items: center;
  border: 1px solid var(--line);
  border-radius: .4rem;
  color: var(--accent);
  font-size: .72rem;
}

.header-controls {
  display: flex;
  align-items: center;
  gap: .35rem;
}

.theme-switch,
.menu-toggle {
  min-height: 2.75rem;
  padding: .35rem .55rem;
  border: 1px solid var(--line);
  border-radius: .38rem;
  background: transparent;
  color: var(--ink);
  font-size: .8rem;
  font-weight: 650;
  cursor: pointer;
}

.theme-switch {
  display: inline-flex;
  align-items: center;
  gap: .4rem;
}

.theme-switch:hover,
.menu-toggle:hover {
  border-color: var(--accent);
}

.switch-track {
  display: block;
  width: 1.65rem;
  padding: .125rem;
  border: 1px solid currentColor;
  border-radius: 1rem;
  color: var(--muted);
}

.switch-track::before {
  display: block;
  width: .55rem;
  height: .55rem;
  border-radius: 50%;
  background: currentColor;
  content: '';
}

.theme-switch[aria-checked="true"] .switch-track {
  background: var(--accent);
  color: var(--button-text);
  border-color: var(--accent);
}

.theme-switch[aria-checked="true"] .switch-track::before {
  margin-inline-start: auto;
}

.primary-nav {
  display: flex;
  align-items: center;
  gap: clamp(.65rem, 2vw, 1.55rem);
}

.primary-nav a {
  padding-block: .45rem;
  border-bottom: 2px solid transparent;
  color: var(--muted);
  font-size: .88rem;
  font-weight: 650;
  text-decoration: none;
  white-space: nowrap;
}

.primary-nav a:hover,
.primary-nav .router-link-active {
  color: var(--accent);
}

.primary-nav .router-link-active {
  border-color: var(--accent);
}

.primary-nav a[href="/"]:not(.router-link-exact-active) {
  border-color: transparent;
  color: var(--muted);
}

.primary-nav a[href="/"]:not(.router-link-exact-active):hover {
  color: var(--accent);
}

.menu-toggle {
  display: none;
}

@media (max-width: 44rem) {
  .header-inner {
    min-height: 3.5rem;
    flex-wrap: wrap;
    gap: 0;
  }

  .menu-toggle {
    display: block;
  }

  .primary-nav {
    display: none;
    width: 100%;
    padding-block: .5rem .85rem;
  }

  .primary-nav.open {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: .3rem 1rem;
  }

  .primary-nav a {
    min-height: 2.75rem;
  }
}
</style>
