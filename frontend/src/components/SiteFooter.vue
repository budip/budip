<template>
  <footer class="site-footer">
    <div class="site-shell footer-inner">
      <p>Budi Prasetya Chen <span>·</span> Digital Lab</p>
      <nav aria-label="Contact and profiles">
        <a href="https://github.com/budip">GitHub</a>
        <a href="mailto:bpchen@gmail.com">Contact</a>
      </nav>
    </div>
  </footer>
</template>

<style scoped>
.site-footer {
  border-top: 1px solid var(--line);
}

.footer-inner {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  justify-content: space-between;
  gap: .7rem 1.45rem;
  padding-block: 1rem;
  color: var(--muted);
  font-size: .85rem;
}

.footer-inner p {
  margin: 0;
}

.footer-inner p span {
  padding-inline: .2rem;
}

nav {
  display: flex;
  gap: 1.35rem;
}

nav a {
  color: var(--ink);
  font-weight: 650;
}
</style>
