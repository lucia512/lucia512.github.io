<script setup>
import { teachers } from '../data/site'
import { research } from '../data/research'
import AppIcon from './AppIcon.vue'

function scrollToTop() {
  window.scrollTo({ top: 0, behavior: 'smooth' })
}
</script>

<template>
  <footer class="footer" id="about">
    <div class="wrap footer__top">
      <div class="footer__brand">
        <span class="eyebrow eyebrow--light">关于本课题</span>
        <h2>让 AI 伦理，<br />长在课堂里。</h2>
        <p>
          「{{ research.title }}」以两节研究课为载体，记录从设计、试教到反思的实践过程。这里呈现课例、过程性资料与阶段成果，供教学交流与课题研讨使用。
        </p>
      </div>
      <div class="footer__links">
        <div class="footer__col">
          <span class="footer__label">课题页面</span>
          <RouterLink to="/research">研究概况<span>背景 · 问题 · 设计</span></RouterLink>
          <RouterLink to="/reports">调研报告<span>问卷分析 · 文献综述</span></RouterLink>
          <RouterLink to="/">首页<span>课题展示</span></RouterLink>
        </div>
        <div class="footer__col">
          <span class="footer__label">研究课例</span>
          <RouterLink v-for="teacher in teachers" :key="teacher.slug" :to="`/teacher/${teacher.slug}`">
            {{ teacher.caseLabel }} · {{ teacher.name }}
            <span>{{ teacher.course.short }}</span>
          </RouterLink>
        </div>
      </div>
    </div>

    <div class="wrap footer__bottom">
      <span>© 2026 明辨 · 生成式 AI 伦理素养培育实践研究</span>
      <span class="footer__note">课件、文档与课堂影像版权归执教教师所有，仅用于教学交流。</span>
      <a href="#" class="footer__top-link" @click.prevent="scrollToTop">
        回到顶部 <AppIcon name="arrow-up-right" :size="14" />
      </a>
    </div>
  </footer>
</template>

<style scoped>
.footer {
  background: var(--ink);
  color: #f2ead9;
  padding: 78px 0 26px;
  position: relative;
  overflow: hidden;
}

.footer::before {
  content: "";
  position: absolute;
  right: -10%;
  top: -40%;
  width: 60%;
  height: 120%;
  background: radial-gradient(circle, rgba(176, 124, 47, 0.16), transparent 62%);
  pointer-events: none;
}

.footer__top {
  display: grid;
  grid-template-columns: 1.2fr 0.8fr;
  gap: 60px;
  padding-bottom: 56px;
  border-bottom: 1px solid rgba(255, 255, 255, 0.1);
  position: relative;
}

.eyebrow--light {
  color: rgba(242, 234, 217, 0.55);
}

.footer__brand h2 {
  font-family: var(--serif);
  font-size: clamp(30px, 3.4vw, 46px);
  line-height: 1.28;
  margin: 18px 0 20px;
  letter-spacing: -0.01em;
}

.footer__brand p {
  max-width: 480px;
  font-size: 13.5px;
  line-height: 1.9;
  color: rgba(242, 234, 217, 0.62);
}

.footer__links {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 30px;
}

.footer__col {
  display: flex;
  flex-direction: column;
  gap: 14px;
}

.footer__label {
  font-family: var(--mono);
  font-size: 10px;
  letter-spacing: 0.18em;
  color: rgba(242, 234, 217, 0.4);
  margin-bottom: 4px;
}

.footer__col a {
  display: flex;
  flex-direction: column;
  gap: 3px;
  font-family: var(--serif);
  font-size: 17px;
  color: #f2ead9;
  transition: color 0.2s ease;
}

.footer__col a:hover {
  color: var(--gold-soft);
}

.footer__col a span {
  font-family: var(--sans);
  font-size: 11px;
  color: rgba(242, 234, 217, 0.42);
  letter-spacing: 0.02em;
}

.footer__bottom {
  display: flex;
  align-items: center;
  gap: 20px;
  padding-top: 22px;
  font-size: 11px;
  color: rgba(242, 234, 217, 0.45);
}

.footer__note {
  flex: 1;
}

.footer__top-link {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  color: rgba(242, 234, 217, 0.7);
  transition: color 0.2s ease;
}

.footer__top-link:hover {
  color: var(--gold-soft);
}

@media (max-width: 900px) {
  .footer__top {
    grid-template-columns: 1fr;
    gap: 42px;
  }
}

@media (max-width: 600px) {
  .footer {
    padding-top: 56px;
  }
  .footer__links {
    grid-template-columns: 1fr 1fr;
    gap: 20px;
  }
  .footer__bottom {
    flex-wrap: wrap;
    gap: 10px;
  }
  .footer__note {
    order: 3;
    flex-basis: 100%;
  }
}
</style>
