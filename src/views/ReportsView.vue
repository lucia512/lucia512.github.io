<script setup>
import { reports } from '../data/site'
import AppIcon from '../components/AppIcon.vue'
import ResourceCard from '../components/ResourceCard.vue'

const facts = [
  { value: '416', unit: '份', label: '有效问卷' },
  { value: '15', unit: '题', label: '问卷题目' },
  { value: '4', unit: '个', label: '研究维度' },
  { value: '2', unit: '份', label: '调研报告' },
]

function scrollToReports(event) {
  event.preventDefault()
  document.getElementById('reports')?.scrollIntoView({ behavior: 'smooth' })
}

const points = [
  {
    title: '用数据定位真实问题',
    text: '416 份初中生问卷呈现「基础认知达标、深度认知不足」的现状，帮助课题判断学生真正缺的是什么。',
  },
  {
    title: '用文献建立分析框架',
    text: '围绕政策与素养框架、内涵与实施路径、课程融入与实践三条线索，梳理已有研究，明确本课题的实践位置。',
  },
  {
    title: '用证据校准课例设计',
    text: '把调研发现转化为两节课例的学习任务、课堂评价表与小组积分工具，让研究结论回到课堂。',
  },
]
</script>

<template>
  <div class="reports-page">
    <header class="rp-hero">
      <div class="wrap">
        <nav class="crumb" aria-label="面包屑">
          <RouterLink to="/">首页</RouterLink>
          <span>/</span>
          <RouterLink to="/research">研究概况</RouterLink>
          <span>/</span>
          <span>调研报告</span>
        </nav>

        <div class="rp-hero__grid">
          <div class="rp-hero__main">
            <p class="eyebrow" v-reveal>课题资料 · 调研报告</p>
            <h1 v-reveal="{ delay: 50 }">先把问题<br />看清楚</h1>
            <p class="rp-hero__lede" v-reveal="{ delay: 100 }">
              课题以一项现状调查与一份文献综述作为研究起点：416 份初中生问卷，回答「学生现在处于哪里」；一份文献综述，回答「研究已经走到哪里、课堂还能往哪里走」。
            </p>
            <div class="rp-hero__tags" v-reveal="{ delay: 140 }">
              <span>现状调查</span>
              <span>文献综述</span>
              <span>416 份问卷</span>
            </div>
            <div class="rp-hero__actions" v-reveal="{ delay: 180 }">
              <a href="#reports" class="btn" @click="scrollToReports">
                在线阅读报告
                <AppIcon name="arrow-down" :size="16" />
              </a>
              <RouterLink to="/research" class="btn btn--ghost">
                回到研究概况
                <AppIcon name="arrow-right" :size="16" />
              </RouterLink>
            </div>
          </div>

          <dl class="rp-facts" v-reveal="{ delay: 120, y: 26 }">
            <div v-for="fact in facts" :key="fact.label">
              <dt>{{ fact.label }}</dt>
              <dd>{{ fact.value }}<em>{{ fact.unit }}</em></dd>
            </div>
          </dl>
        </div>
      </div>
    </header>

    <section id="reports" class="rp-section">
      <div class="wrap">
        <div class="section-head" v-reveal>
          <span class="section-head__no">01 / 调研资料</span>
          <h2>两份报告，<br />回答两个起点问题</h2>
          <p>报告仅提供网页在线阅读，支持全文检索与表格、图表的清晰查看。</p>
        </div>

        <div class="res-grid rp-grid">
          <ResourceCard
            v-for="report in reports"
            :key="report.id"
            :resource="report"
            accent="#2F6153"
            soft="#E4EFE7"
          />
        </div>
      </div>
    </section>

    <section class="rp-section rp-section--soft">
      <div class="wrap">
        <div class="section-head" v-reveal>
          <span class="section-head__no">02 / 调研与课堂</span>
          <h2>调研不是背景，<br />而是设计的起点</h2>
          <p>从数据到课例，课题尝试让每一份调研证据都能落到课堂任务与评价工具上。</p>
        </div>

        <div class="rp-points">
          <article v-for="(point, index) in points" :key="point.title" v-reveal="{ delay: index * 100 }">
            <span class="rp-points__no">0{{ index + 1 }}</span>
            <h3>{{ point.title }}</h3>
            <p>{{ point.text }}</p>
          </article>
        </div>
      </div>
    </section>

    <section class="rp-next">
      <div class="wrap rp-next__inner">
        <div>
          <span class="eyebrow">下一步</span>
          <h2>从调研，走向两节研究课。</h2>
        </div>
        <div class="rp-next__links">
          <RouterLink to="/research" class="rp-next__link">
            研究概况
            <AppIcon name="arrow-right" :size="15" />
          </RouterLink>
          <RouterLink to="/teacher/liu" class="rp-next__link rp-next__link--solid">
            进入课例二
            <AppIcon name="arrow-up-right" :size="15" />
          </RouterLink>
        </div>
      </div>
    </section>
  </div>
</template>

<style scoped>
.crumb {
  display: flex;
  align-items: center;
  gap: 9px;
  font-size: 11.5px;
  color: var(--muted);
  padding: 6px 0 30px;
}

.crumb a:hover {
  color: var(--ink);
}

.crumb span:last-child {
  color: var(--ink-soft);
}

.rp-hero {
  position: relative;
  padding: 26px 0 74px;
  overflow: hidden;
  background:
    radial-gradient(circle at 82% 14%, rgba(47, 90, 75, 0.13), transparent 34%),
    radial-gradient(circle at 12% 0%, rgba(176, 124, 47, 0.11), transparent 28%),
    linear-gradient(180deg, #f7f0e2, var(--paper) 88%);
}

.rp-hero__grid {
  display: grid;
  grid-template-columns: minmax(0, 1.15fr) minmax(0, 0.85fr);
  gap: 64px;
  align-items: center;
}

.rp-hero__main h1 {
  font-family: var(--serif);
  font-size: clamp(52px, 6.6vw, 92px);
  line-height: 1.06;
  letter-spacing: -0.02em;
  margin: 20px 0 20px;
}

.rp-hero__lede {
  max-width: 590px;
  font-size: 14.5px;
  line-height: 1.95;
  color: var(--muted);
}

.rp-hero__tags {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
  margin-top: 22px;
}

.rp-hero__tags span {
  padding: 6px 12px;
  border-radius: 999px;
  background: #e4efe7;
  color: var(--green-2);
  font-size: 11.5px;
}

.rp-hero__actions {
  display: flex;
  flex-wrap: wrap;
  gap: 12px;
  margin-top: 28px;
}

.rp-facts {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 0;
  margin: 0;
  border-top: 1px solid var(--line-strong);
  border-left: 1px solid var(--line-strong);
}

.rp-facts div {
  padding: 24px 26px 26px;
  border-right: 1px solid var(--line-strong);
  border-bottom: 1px solid var(--line-strong);
  background: rgba(255, 253, 248, 0.38);
}

.rp-facts dt {
  font-family: var(--mono);
  font-size: 9.5px;
  letter-spacing: 0.12em;
  color: var(--muted);
}

.rp-facts dd {
  margin: 10px 0 0;
  font-family: var(--serif);
  font-size: 44px;
  line-height: 1;
  color: var(--ink);
}

.rp-facts dd em {
  font-style: normal;
  font-family: var(--sans);
  font-size: 11px;
  color: var(--muted);
  margin-left: 4px;
}

.rp-section {
  padding: 88px 0;
}

.rp-section--soft {
  background: #f5ecdb;
  border-top: 1px solid var(--line);
  border-bottom: 1px solid var(--line);
}

.rp-grid {
  grid-template-columns: repeat(2, minmax(0, 1fr));
}

.rp-points {
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 32px;
}

.rp-points article {
  padding-top: 22px;
  border-top: 1px solid color-mix(in srgb, var(--green-2) 32%, transparent);
}

.rp-points__no {
  font-family: var(--mono);
  font-size: 10px;
  color: var(--gold);
}

.rp-points h3 {
  font-family: var(--serif);
  font-size: 24px;
  font-weight: 600;
  margin: 13px 0 10px;
}

.rp-points p {
  font-size: 13px;
  line-height: 1.9;
  color: var(--muted);
}

.rp-next {
  padding: 0 0 96px;
}

.rp-next__inner {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 40px;
  padding: 38px 42px;
  border-radius: 22px;
  background: var(--green);
  color: #f3ecdc;
}

.rp-next__inner .eyebrow {
  color: rgba(243, 236, 220, 0.5);
}

.rp-next h2 {
  font-family: var(--serif);
  font-size: clamp(26px, 3vw, 40px);
  font-weight: 600;
  margin-top: 12px;
}

.rp-next__links {
  display: flex;
  gap: 12px;
  flex: 0 0 auto;
}

.rp-next__link {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  height: 44px;
  padding: 0 18px;
  border-radius: 999px;
  border: 1px solid rgba(255, 255, 255, 0.24);
  font-size: 12.5px;
  color: #f3ecdc;
  transition: border-color 0.2s ease, background 0.2s ease;
}

.rp-next__link:hover {
  border-color: var(--gold-soft);
}

.rp-next__link--solid {
  background: var(--gold);
  border-color: var(--gold);
  color: var(--ink);
  font-weight: 600;
}

@media (max-width: 960px) {
  .rp-hero__grid {
    grid-template-columns: 1fr;
    gap: 40px;
  }
  .rp-facts {
    max-width: 560px;
  }
  .rp-points {
    grid-template-columns: 1fr;
    gap: 26px;
  }
  .rp-next__inner {
    flex-direction: column;
    align-items: flex-start;
  }
}

@media (max-width: 760px) {
  .rp-section {
    padding: 68px 0;
  }
  .rp-hero {
    padding-bottom: 56px;
  }
  .rp-hero__main h1 {
    font-size: clamp(44px, 12vw, 64px);
  }
  .rp-grid {
    grid-template-columns: 1fr;
  }
  .rp-next {
    padding-bottom: 66px;
  }
  .rp-next__inner {
    padding: 28px 24px;
  }
  .rp-facts dd {
    font-size: 38px;
  }
}
</style>
