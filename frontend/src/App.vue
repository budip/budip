<template>
  <a href="#main-content" class="lab-button skip-link">Skip to content</a>
  <Navbar />
  <main id="main-content" class="site-main" tabindex="-1">
    <RouterView />
  </main>
  <SiteFooter />
</template>

<script setup>
import Navbar from './components/Navbar.vue'
import SiteFooter from './components/SiteFooter.vue'
</script>
