<script setup>
import { onMounted, onUnmounted, ref } from 'vue'
import { teachers } from '../data/site'

const scrolled = ref(false)

function onScroll() {
  scrolled.value = window.scrollY > 24
}

onMounted(() => {
  onScroll()
  window.addEventListener('scroll', onScroll, { passive: true })
})

onUnmounted(() => window.removeEventListener('scroll', onScroll))
</script>

<template>
  <header class="nav" :class="{ 'is-scrolled': scrolled }">
    <div class="wrap nav__inner">
      <RouterLink to="/" class="brand" aria-label="明辨 · 生成式 AI 伦理素养培育实践研究 · 返回首页">
        <svg class="brand__mark" viewBox="0 0 40 40" fill="none" aria-hidden="true">
          <circle cx="15" cy="20" r="10.5" stroke="currentColor" stroke-width="1.6" />
          <circle cx="25" cy="20" r="10.5" stroke="currentColor" stroke-width="1.6" opacity=".55" />
          <circle cx="20" cy="20" r="2.1" fill="currentColor" />
        </svg>
        <span class="brand__text">
          <strong>明辨</strong>
          <em>AI 伦理素养 · 实践研究</em>
        </span>
      </RouterLink>

      <nav class="nav__links" aria-label="主导航">
        <RouterLink to="/" class="nav__link nav__link--home" exact-active-class="is-active">首页</RouterLink>
        <RouterLink to="/research" class="nav__link" active-class="is-active">研究概况</RouterLink>
        <RouterLink to="/reports" class="nav__link" active-class="is-active">调研报告</RouterLink>
        <RouterLink
          v-for="teacher in teachers"
          :key="teacher.slug"
          :to="`/teacher/${teacher.slug}`"
          class="nav__link"
          active-class="is-active"
        >
          {{ teacher.name }}
        </RouterLink>
      </nav>

      <div class="nav__meta">
        <span class="nav__dot" aria-hidden="true"></span>
        2026 · 课题实践
      </div>
    </div>
  </header>
</template>

<style scoped>
.nav {
  position: sticky;
  top: 0;
  z-index: 60;
  border-bottom: 1px solid transparent;
  transition: background 0.35s ease, border-color 0.35s ease, backdrop-filter 0.35s ease;
}

.nav.is-scrolled {
  background: rgba(247, 242, 232, 0.86);
  border-bottom-color: var(--line);
  backdrop-filter: blur(14px) saturate(1.1);
}

.nav__inner {
  height: var(--nav-h);
  display: flex;
  align-items: center;
  gap: 32px;
}

.brand {
  display: inline-flex;
  align-items: center;
  gap: 11px;
  color: var(--ink);
}

.brand__mark {
  width: 33px;
  height: 33px;
  color: var(--gold-deep);
  transition: transform 0.6s cubic-bezier(0.2, 0.65, 0.3, 1);
}

.brand:hover .brand__mark {
  transform: rotate(180deg);
}

.brand__text {
  display: flex;
  flex-direction: column;
  line-height: 1.1;
}

.brand__text strong {
  font-family: var(--serif);
  font-size: 19px;
  letter-spacing: 0.14em;
}

.brand__text em {
  font-style: normal;
  font-size: 9px;
  letter-spacing: 0.18em;
  color: var(--muted);
  margin-top: 3px;
}

.nav__links {
  display: flex;
  align-items: center;
  gap: 4px;
  margin-left: 10px;
}

.nav__link {
  position: relative;
  padding: 9px 15px;
  border-radius: 999px;
  font-size: 13.5px;
  color: var(--muted);
  transition: color 0.2s ease, background 0.2s ease;
}

.nav__link:hover {
  color: var(--ink);
  background: rgba(255, 253, 248, 0.7);
}

.nav__link.is-active {
  color: var(--ink);
  font-weight: 600;
}

.nav__link.is-active::after {
  content: "";
  position: absolute;
  left: 15px;
  right: 15px;
  bottom: 3px;
  height: 1.5px;
  background: var(--gold);
}

.nav__meta {
  display: flex;
  align-items: center;
  gap: 8px;
  margin-left: auto;
  font-family: var(--mono);
  font-size: 10.5px;
  letter-spacing: 0.1em;
  color: var(--muted);
}

.nav__dot {
  width: 6px;
  height: 6px;
  border-radius: 50%;
  background: var(--gold);
  box-shadow: 0 0 0 4px rgba(176, 124, 47, 0.13);
}

@media (max-width: 860px) {
  .nav__inner {
    gap: 16px;
  }
  .nav__meta {
    display: none;
  }
  .brand__text em {
    display: none;
  }
  .nav__links {
    margin-left: auto;
  }
  .nav__link {
    padding: 8px 11px;
  }
}

@media (max-width: 700px) {
  .nav__link--home {
    display: none;
  }
}

@media (max-width: 480px) {
  .brand__mark {
    width: 28px;
    height: 28px;
  }
  .brand__text strong {
    font-size: 17px;
  }
  .nav__link {
    font-size: 12px;
    padding: 7px 7px;
  }
}
</style>
