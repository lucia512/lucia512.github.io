<script setup>
import { teachers, reports, asset } from '../data/site'
import { research } from '../data/research'
import AppIcon from '../components/AppIcon.vue'

const docCount = teachers.reduce(
  (total, teacher) => total + teacher.resources.filter((resource) => resource.kind === 'doc').length,
  0,
)
const recordCount = teachers.reduce(
  (total, teacher) =>
    total + (teacher.resources.find((resource) => resource.kind === 'gallery')?.images.length || 0),
  0,
)
const appCount = teachers.reduce(
  (total, teacher) => total + teacher.resources.filter((resource) => resource.kind === 'app').length,
  0,
)
const slideCount = teachers.reduce((total, teacher) => total + teacher.pptCount, 0)

function goSection(selector, event) {
  event.preventDefault()
  document.querySelector(selector)?.scrollIntoView({ behavior: 'smooth', block: 'start' })
}
</script>

<template>
  <div class="research-page">
    <header class="r-hero">
      <span class="r-hero__mark" aria-hidden="true">研</span>
      <div class="wrap">
        <nav class="crumb" aria-label="面包屑">
          <RouterLink to="/">首页</RouterLink>
          <span>/</span>
          <span>研究概况</span>
        </nav>

        <div class="r-hero__grid">
          <div class="r-hero__main">
            <p class="eyebrow" v-reveal>课题研究 · 实践研究</p>
            <h1 v-reveal="{ delay: 50 }">让 <em>AI</em> 伦理<br />长在课堂里</h1>
            <p class="r-hero__title" v-reveal="{ delay: 90 }">{{ research.displayTitle }}</p>
            <p class="r-hero__lede" v-reveal="{ delay: 130 }">{{ research.summary }}</p>
            <div class="r-hero__actions" v-reveal="{ delay: 170 }">
              <a href="#cases" class="btn" @click="goSection('#cases', $event)">
                查看研究课例
                <AppIcon name="arrow-down" :size="16" />
              </a>
              <RouterLink to="/teacher/yang" class="btn btn--ghost">
                从课例一开始
                <AppIcon name="arrow-right" :size="16" />
              </RouterLink>
            </div>
          </div>

          <aside class="r-file" v-reveal="{ delay: 120, y: 26 }">
            <div class="r-file__head">
              <span>研究档案</span>
              <span>DOSSIER / 01</span>
            </div>
            <dl class="r-file__list">
              <div>
                <dt>研究场域</dt>
                <dd>中小学信息科技课堂</dd>
              </div>
              <div>
                <dt>研究课例</dt>
                <dd><strong>2</strong><span>节</span></dd>
              </div>
              <div>
                <dt>过程文档</dt>
                <dd><strong>{{ docCount }}</strong><span>份</span></dd>
              </div>
              <div>
                <dt>课堂记录</dt>
                <dd><strong>{{ recordCount }}</strong><span>份</span></dd>
              </div>
              <div>
                <dt>调研报告</dt>
                <dd><strong>{{ reports.length }}</strong><span>份</span></dd>
              </div>
            </dl>
            <div class="r-file__keys">
              <span v-for="keyword in research.keywords" :key="keyword">{{ keyword }}</span>
            </div>
          </aside>
        </div>
      </div>
    </header>

    <section class="r-section">
      <div class="wrap">
        <div class="section-head" v-reveal>
          <span class="section-head__no">01 / 研究背景</span>
          <h2>为什么是 AI 伦理，<br />为什么是现在</h2>
        </div>
        <div class="r-bg">
          <div class="r-prose" v-reveal>
            <p v-for="paragraph in research.background" :key="paragraph">{{ paragraph }}</p>
          </div>
          <aside class="r-quote" v-reveal="{ delay: 120 }">
            <span class="r-quote__mark" aria-hidden="true">“</span>
            <p>学生不缺使用 AI 的机会，缺的是判断 AI 的机会。</p>
            <span class="r-quote__from">研究札记</span>
          </aside>
        </div>
      </div>
    </section>

    <section class="r-section r-section--soft">
      <div class="wrap">
        <div class="section-head" v-reveal>
          <span class="section-head__no">02 / 核心概念</span>
          <h2>伦理素养，<br />不只是「知道」</h2>
          <p>我们把生成式 AI 伦理素养拆成三个相互支撑的维度，作为课例设计与课堂观察的参照。</p>
        </div>

        <p class="r-definition" v-reveal>
          生成式 AI 伦理素养，是指在真实情境中识别 AI 输出的事实错误、价值偏差与使用风险；理解数据、算法与人的选择之间的关系；形成「先质疑、再核验、负责任使用」的判断与行动能力。
        </p>

        <div class="r-concepts">
          <article
            v-for="(concept, index) in research.concepts"
            :key="concept.label"
            class="r-concept"
            v-reveal="{ delay: index * 100 }"
          >
            <span class="r-concept__label">{{ concept.label }}</span>
            <h3>{{ concept.title }}</h3>
            <p>{{ concept.text }}</p>
          </article>
        </div>
      </div>
    </section>

    <section class="r-section">
      <div class="wrap">
        <div class="section-head" v-reveal>
          <span class="section-head__no">03 / 研究问题</span>
          <h2>三个问题，<br />指向同一件事</h2>
          <p>问题从课堂中来，也回到课堂中去。两节课例，是对这三组问题的阶段性回应。</p>
        </div>
        <ol class="r-questions">
          <li v-for="(question, index) in research.questions" :key="question" v-reveal="{ delay: index * 110 }">
            <span class="r-questions__no">Q{{ index + 1 }}</span>
            <p>{{ question }}</p>
          </li>
        </ol>
      </div>
    </section>

    <section class="r-section r-section--dark">
      <div class="wrap">
        <div class="section-head section-head--light" v-reveal>
          <span class="section-head__no">04 / 研究设计</span>
          <h2>研究，在课堂里发生</h2>
          <p>以课例研究为主线，辅以课堂观察、同伴研讨与教学反思，让每一次试教都成为下一次设计的依据。</p>
        </div>

        <div class="r-design">
          <ol class="r-cycle">
            <li v-for="(step, index) in research.designSteps" :key="step.name" v-reveal="{ delay: index * 70 }">
              <span class="r-cycle__no">0{{ index + 1 }}</span>
              <strong>{{ step.name }}</strong>
              <span>{{ step.note }}</span>
            </li>
          </ol>

          <aside class="r-sources" v-reveal="{ delay: 140 }">
            <span class="r-sources__label">过程性资料</span>
            <ul>
              <li v-for="source in research.sources" :key="source">{{ source }}</li>
            </ul>
            <p>所有资料均在课例页面中公开，可在线预览。</p>
          </aside>
        </div>
      </div>
    </section>

    <section id="reports" class="r-section r-section--soft">
      <div class="wrap">
        <div class="section-head" v-reveal>
          <span class="section-head__no">05 / 调研报告</span>
          <h2>先把问题<br />看清楚</h2>
          <p>一项现状调查、一份文献综述，构成本课题的起点：既看学生现在在哪里，也看研究已经走到哪里。</p>
        </div>

        <div class="r-report-list">
          <RouterLink
            v-for="report in reports"
            :key="report.id"
            :to="`/preview/${report.id}`"
            class="r-report-row"
            v-reveal
          >
            <span class="r-report-row__type">REPORT</span>
            <div class="r-report-row__main">
              <h3>{{ report.title }}</h3>
              <p>{{ report.desc }}</p>
            </div>
            <span class="r-report-row__more">
              在线阅读
              <AppIcon name="arrow-up-right" :size="14" />
            </span>
          </RouterLink>
        </div>

        <RouterLink to="/reports" class="r-reports__link">
          进入调研报告页面
          <AppIcon name="arrow-right" :size="15" />
        </RouterLink>
      </div>
    </section>

    <section id="cases" class="r-section">
      <div class="wrap">
        <div class="section-head" v-reveal>
          <span class="section-head__no">06 / 研究课例</span>
          <h2>两节课，<br />两种看见 AI 的方式</h2>
          <p>一节从「AI 会出错」出发，一节走向「AI 有偏见」。两个课例共享同一种课堂姿态：不急着把 AI 当作答案。</p>
        </div>

        <div class="r-cases">
          <RouterLink
            v-for="(teacher, index) in teachers"
            :key="teacher.slug"
            :to="`/teacher/${teacher.slug}`"
            class="r-case"
            :style="{
              '--accent': teacher.accent,
              '--accent-ink': teacher.accentInk,
              '--soft': teacher.soft,
            }"
            v-reveal="{ delay: index * 120 }"
          >
            <div class="r-case__media">
              <img :src="asset(teacher.cardCover)" :alt="teacher.course.title" />
              <span class="r-case__no">{{ teacher.caseLabel }}</span>
              <span class="r-case__grade">{{ teacher.grade }} · {{ teacher.subject }}</span>
            </div>
            <div class="r-case__body">
              <div class="r-case__who">
                <span class="r-case__avatar">{{ teacher.name[0] }}</span>
                <div>
                  <strong>{{ teacher.name }}</strong>
                  <span>{{ teacher.school }}</span>
                </div>
              </div>
              <h3>{{ teacher.course.title }}</h3>
              <p class="r-case__focus">研究聚焦 · {{ teacher.researchFocus }}</p>
              <p class="r-case__question">{{ teacher.researchQuestion }}</p>
              <div class="r-case__foot">
                <span>{{ teacher.course.subtitle }}</span>
                <span class="r-case__open">
                  查看课例
                  <AppIcon name="arrow-up-right" :size="14" />
                </span>
              </div>
            </div>
          </RouterLink>
        </div>
      </div>
    </section>

    <section class="r-section r-section--soft">
      <div class="wrap">
        <div class="section-head" v-reveal>
          <span class="section-head__no">07 / 阶段成果</span>
          <h2>正在形成的，<br />一份实践答案</h2>
          <p>阶段成果以课例与过程性资料为主，呈现研究如何从两节课，逐步沉淀为可迁移的课堂路径。</p>
        </div>

        <dl class="r-outcome-stats" v-reveal>
          <div>
            <dt>研究课例</dt>
            <dd>2<em>节</em></dd>
          </div>
          <div>
            <dt>教学课件</dt>
            <dd>{{ slideCount }}<em>页</em></dd>
          </div>
          <div>
            <dt>过程文档</dt>
            <dd>{{ docCount }}<em>份</em></dd>
          </div>
          <div>
            <dt>互动与记录</dt>
            <dd>{{ appCount + recordCount }}<em>个</em></dd>
          </div>
        </dl>

        <div class="r-outcomes">
          <article v-for="(item, index) in research.outcomes" :key="item.title" v-reveal="{ delay: index * 100 }">
            <span class="r-outcomes__no">0{{ index + 1 }}</span>
            <h3>{{ item.title }}</h3>
            <p>{{ item.text }}</p>
          </article>
        </div>

        <p class="r-note" v-reveal>
          本页呈现的是课题阶段性实践与过程性资料，不作为量化研究结论。课例与文档版权归执教教师所有，仅用于教学交流。
        </p>
      </div>
    </section>
  </div>
</template>

<style scoped>
.research-page {
  --r-green: var(--green);
  --r-wash: #f5ecdb;
}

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

/* Hero ----------------------------------------------------------- */
.r-hero {
  position: relative;
  padding: 26px 0 76px;
  overflow: hidden;
  background:
    radial-gradient(circle at 84% 16%, rgba(47, 90, 75, 0.12), transparent 34%),
    radial-gradient(circle at 16% 0%, rgba(176, 124, 47, 0.13), transparent 28%),
    linear-gradient(180deg, #f8f1e2, var(--paper) 88%);
}

.r-hero__mark {
  position: absolute;
  right: -30px;
  bottom: -130px;
  font-family: var(--serif);
  font-size: 430px;
  line-height: 1;
  color: rgba(47, 90, 75, 0.045);
  pointer-events: none;
}

.r-hero__grid {
  position: relative;
  display: grid;
  grid-template-columns: minmax(0, 1.12fr) minmax(0, 0.88fr);
  gap: 64px;
  align-items: center;
}

.r-hero__grid > * {
  min-width: 0;
}

.r-hero h1 {
  font-family: var(--serif);
  font-size: clamp(54px, 7vw, 96px);
  line-height: 1.05;
  letter-spacing: -0.02em;
  margin: 22px 0 18px;
}

.r-hero h1 em {
  position: relative;
  display: inline-block;
  font-family: var(--sans);
  font-style: normal;
  font-weight: 800;
  letter-spacing: -0.05em;
  color: var(--gold-deep);
  z-index: 0;
}

.r-hero h1 em::after {
  content: "";
  position: absolute;
  left: -5%;
  right: -5%;
  bottom: 7%;
  height: 14px;
  background: var(--gold-soft);
  border-radius: 999px;
  transform: rotate(-1.2deg);
  z-index: -1;
}

.r-hero__title {
  max-width: 620px;
  padding-left: 14px;
  border-left: 2px solid var(--gold);
  font-family: var(--serif);
  font-size: 14px;
  line-height: 1.75;
  color: var(--ink-soft);
  letter-spacing: 0.02em;
}

.r-hero__lede {
  max-width: 590px;
  margin-top: 20px;
  font-size: 14.5px;
  line-height: 1.95;
  color: var(--muted);
}

.r-hero__actions {
  display: flex;
  flex-wrap: wrap;
  gap: 12px;
  margin-top: 28px;
}

.r-file {
  padding: 26px 28px 24px;
  border-radius: 18px;
  background: var(--ink);
  color: #f2ead9;
  box-shadow: var(--shadow-float);
  position: relative;
  overflow: hidden;
}

.r-file::after {
  content: "";
  position: absolute;
  right: -30%;
  top: -40%;
  width: 80%;
  height: 120%;
  background: radial-gradient(circle, rgba(217, 174, 106, 0.18), transparent 60%);
  pointer-events: none;
}

.r-file__head {
  display: flex;
  justify-content: space-between;
  gap: 12px;
  padding-bottom: 16px;
  border-bottom: 1px solid rgba(255, 255, 255, 0.12);
  font-family: var(--mono);
  font-size: 9px;
  letter-spacing: 0.16em;
  color: rgba(242, 234, 217, 0.42);
}

.r-file__list {
  margin: 6px 0 18px;
}

.r-file__list div {
  display: flex;
  justify-content: space-between;
  align-items: baseline;
  gap: 16px;
  padding: 11px 0;
  border-bottom: 1px dashed rgba(255, 255, 255, 0.1);
}

.r-file__list dt {
  font-size: 11px;
  color: rgba(242, 234, 217, 0.5);
  letter-spacing: 0.04em;
}

.r-file__list dd {
  margin: 0;
  font-family: var(--serif);
  font-size: 14px;
  color: rgba(242, 234, 217, 0.9);
  text-align: right;
}

.r-file__list dd strong {
  font-size: 25px;
  font-weight: 700;
  color: var(--gold-soft);
  margin-right: 3px;
}

.r-file__list dd span {
  font-family: var(--sans);
  font-size: 10px;
  color: rgba(242, 234, 217, 0.45);
  margin-left: 2px;
}

.r-file__keys {
  display: flex;
  flex-wrap: wrap;
  gap: 7px;
}

.r-file__keys span {
  padding: 5px 9px;
  border-radius: 999px;
  border: 1px solid rgba(255, 255, 255, 0.16);
  font-size: 9.5px;
  color: rgba(242, 234, 217, 0.62);
  letter-spacing: 0.02em;
}

/* Shared sections ------------------------------------------------ */
.r-section {
  padding: 88px 0;
}

.r-section--soft {
  background: var(--r-wash);
  border-top: 1px solid var(--line);
  border-bottom: 1px solid var(--line);
}

.r-section--dark {
  background: var(--green);
  color: #f3ecdc;
  position: relative;
  overflow: hidden;
}

.r-section--dark::before {
  content: "";
  position: absolute;
  inset: 0;
  background:
    radial-gradient(circle at 10% 12%, rgba(217, 174, 106, 0.12), transparent 34%),
    radial-gradient(circle at 88% 90%, rgba(255, 255, 255, 0.06), transparent 40%);
}

.section-head--light {
  position: relative;
}

.section-head--light h2 {
  color: #f3ecdc;
}

.section-head--light p,
.section-head--light .section-head__no {
  color: rgba(243, 236, 220, 0.55);
}

/* Background ----------------------------------------------------- */
.r-bg {
  display: grid;
  grid-template-columns: minmax(0, 1.3fr) minmax(0, 0.7fr);
  gap: 64px;
  align-items: start;
}

.r-prose p {
  font-size: 15.5px;
  line-height: 2.05;
  color: var(--ink-soft);
  margin-bottom: 18px;
}

.r-prose p:first-child::first-letter {
  float: left;
  font-family: var(--serif);
  font-size: 52px;
  line-height: 0.92;
  padding: 6px 10px 0 0;
  color: var(--gold-deep);
}

.r-quote {
  margin: 0;
  padding: 22px 0 0 24px;
  border-left: 1px solid var(--gold);
}

.r-quote__mark {
  font-family: var(--serif);
  font-size: 54px;
  line-height: 0.7;
  color: var(--gold);
  display: block;
  height: 28px;
}

.r-quote p {
  margin-top: 10px;
  font-family: var(--serif);
  font-size: 22px;
  line-height: 1.7;
  color: var(--ink-soft);
}

.r-quote__from {
  display: block;
  margin-top: 14px;
  font-size: 10px;
  letter-spacing: 0.12em;
  color: var(--muted);
}

/* Concepts ------------------------------------------------------- */
.r-definition {
  max-width: 1000px;
  margin-bottom: 46px;
  font-family: var(--serif);
  font-size: clamp(20px, 2.2vw, 27px);
  line-height: 1.8;
  color: var(--ink-soft);
}

.r-concepts {
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 32px;
}

.r-concept {
  padding-top: 22px;
  border-top: 1px solid color-mix(in srgb, var(--green-2) 32%, transparent);
}

.r-concept__label {
  font-family: var(--mono);
  font-size: 10px;
  letter-spacing: 0.16em;
  color: var(--green-2);
}

.r-concept h3 {
  font-family: var(--serif);
  font-size: 25px;
  font-weight: 600;
  margin: 14px 0 10px;
}

.r-concept p {
  font-size: 13px;
  line-height: 1.9;
  color: var(--muted);
}

/* Questions ------------------------------------------------------ */
.r-questions {
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 32px;
}

.r-questions li {
  padding-top: 22px;
  border-top: 1px solid var(--line);
}

.r-questions__no {
  font-family: var(--mono);
  font-size: 10px;
  letter-spacing: 0.12em;
  color: var(--gold);
}

.r-questions p {
  margin-top: 12px;
  font-family: var(--serif);
  font-size: 19px;
  line-height: 1.75;
  color: var(--ink-soft);
}

/* Design --------------------------------------------------------- */
.r-design {
  position: relative;
  display: grid;
  grid-template-columns: minmax(0, 1.35fr) minmax(0, 0.65fr);
  gap: 60px;
  align-items: start;
}

.r-cycle {
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 0;
  border-top: 1px solid rgba(255, 255, 255, 0.16);
}

.r-cycle li {
  position: relative;
  display: flex;
  flex-direction: column;
  gap: 4px;
  padding: 20px 22px 24px 0;
  border-bottom: 1px solid rgba(255, 255, 255, 0.1);
}

.r-cycle li::before {
  content: "";
  position: absolute;
  top: -3.5px;
  left: 0;
  width: 6px;
  height: 6px;
  border-radius: 50%;
  background: var(--gold-soft);
}

.r-cycle__no {
  font-family: var(--mono);
  font-size: 9.5px;
  color: rgba(243, 236, 220, 0.4);
}

.r-cycle strong {
  font-family: var(--serif);
  font-size: 19px;
  font-weight: 600;
  color: #f3ecdc;
}

.r-cycle li > span:last-child {
  font-size: 11px;
  line-height: 1.7;
  color: rgba(243, 236, 220, 0.5);
}

.r-sources {
  padding: 24px 26px;
  border: 1px solid rgba(255, 255, 255, 0.15);
  border-radius: 14px;
  background: rgba(255, 255, 255, 0.04);
}

.r-sources__label {
  font-family: var(--mono);
  font-size: 9.5px;
  letter-spacing: 0.16em;
  color: rgba(243, 236, 220, 0.45);
}

.r-sources ul {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 8px 12px;
  margin: 16px 0 18px;
}

.r-sources li {
  font-size: 12px;
  color: rgba(243, 236, 220, 0.75);
  padding-left: 12px;
  position: relative;
}

.r-sources li::before {
  content: "";
  position: absolute;
  left: 0;
  top: 0.6em;
  width: 4px;
  height: 4px;
  border-radius: 50%;
  background: var(--gold-soft);
}

.r-sources p {
  font-size: 10.5px;
  line-height: 1.8;
  color: rgba(243, 236, 220, 0.4);
}

/* Cases ---------------------------------------------------------- */
.r-cases {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 28px;
}

.r-case {
  display: flex;
  flex-direction: column;
  overflow: hidden;
  border: 1px solid var(--line);
  border-radius: 20px;
  background: var(--paper-3);
  transition: transform 0.4s ease, box-shadow 0.4s ease, border-color 0.4s ease;
}

.r-case:hover {
  transform: translateY(-7px);
  border-color: var(--accent);
  box-shadow: var(--shadow-card);
}

.r-case__media {
  position: relative;
  aspect-ratio: 16 / 9;
  overflow: hidden;
  background: var(--soft);
}

.r-case__media::after {
  content: "";
  position: absolute;
  inset: auto 0 0 0;
  height: 48%;
  background: linear-gradient(transparent, rgba(10, 8, 5, 0.6));
  pointer-events: none;
}

.r-case__media img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  transition: transform 0.8s cubic-bezier(0.2, 0.65, 0.3, 1);
}

.r-case:hover .r-case__media img {
  transform: scale(1.035);
}

.r-case__no {
  position: absolute;
  left: 18px;
  bottom: 12px;
  z-index: 1;
  font-family: var(--serif);
  font-size: 30px;
  color: #fff;
  text-shadow: 0 3px 18px rgba(0, 0, 0, 0.4);
}

.r-case__grade {
  position: absolute;
  top: 14px;
  right: 14px;
  z-index: 1;
  padding: 5px 10px;
  border-radius: 999px;
  background: rgba(20, 16, 10, 0.6);
  color: rgba(255, 255, 255, 0.88);
  font-size: 10px;
  letter-spacing: 0.04em;
  backdrop-filter: blur(6px);
}

.r-case__body {
  display: flex;
  flex: 1;
  flex-direction: column;
  gap: 11px;
  padding: 24px 26px 20px;
}

.r-case__who {
  display: flex;
  align-items: center;
  gap: 11px;
}

.r-case__avatar {
  display: grid;
  place-items: center;
  width: 38px;
  height: 38px;
  border-radius: 50%;
  background: var(--soft);
  border: 1px solid color-mix(in srgb, var(--accent) 35%, transparent);
  color: var(--accent-ink);
  font-family: var(--serif);
  font-size: 16px;
}

.r-case__who div {
  display: flex;
  flex-direction: column;
  gap: 1px;
}

.r-case__who strong {
  font-family: var(--serif);
  font-size: 15px;
  letter-spacing: 0.05em;
}

.r-case__who span {
  font-size: 10.5px;
  color: var(--muted);
}

.r-case h3 {
  font-family: var(--serif);
  font-size: 25px;
  line-height: 1.35;
  margin-top: 4px;
}

.r-case__focus {
  font-family: var(--mono);
  font-size: 10px;
  letter-spacing: 0.06em;
  color: var(--accent-ink);
}

.r-case__question {
  font-size: 12.5px;
  line-height: 1.8;
  color: var(--muted);
}

.r-case__foot {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 12px;
  margin-top: auto;
  padding-top: 14px;
  border-top: 1px dashed var(--line);
  font-size: 10.5px;
  color: var(--muted-2);
}

.r-case__open {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  color: var(--accent-ink);
  font-family: var(--sans);
  font-size: 11.5px;
  font-weight: 600;
}

/* Reports -------------------------------------------------------- */
.r-report-list {
  border-top: 1px solid var(--line);
}

.r-report-row {
  display: grid;
  grid-template-columns: 90px minmax(0, 1fr) auto;
  gap: 26px;
  align-items: start;
  padding: 24px 0;
  border-bottom: 1px solid var(--line);
}

.r-report-row__type {
  font-family: var(--mono);
  font-size: 9.5px;
  letter-spacing: 0.16em;
  color: var(--green-2);
  padding-top: 5px;
}

.r-report-row__main h3 {
  font-family: var(--serif);
  font-size: 23px;
  line-height: 1.4;
  font-weight: 600;
  margin-bottom: 8px;
  transition: color 0.2s ease;
}

.r-report-row:hover .r-report-row__main h3 {
  color: var(--green-2);
}

.r-report-row__main p {
  max-width: 760px;
  font-size: 12.5px;
  line-height: 1.85;
  color: var(--muted);
}

.r-report-row__more {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  padding-top: 3px;
  font-size: 11.5px;
  font-weight: 600;
  color: var(--green-2);
  white-space: nowrap;
}

.r-reports__link {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  margin-top: 24px;
  padding-bottom: 4px;
  border-bottom: 1px solid var(--green-2);
  font-size: 12.5px;
  font-weight: 600;
  color: var(--green-2);
}

/* Outcomes ------------------------------------------------------- */
.r-outcome-stats {
  display: grid;
  grid-template-columns: repeat(4, minmax(0, 1fr));
  gap: 24px;
  margin: 0 0 44px;
  padding: 26px 0;
  border-top: 1px solid var(--line);
  border-bottom: 1px solid var(--line);
}

.r-outcome-stats div {
  padding-left: 20px;
  border-left: 1px solid var(--line);
}

.r-outcome-stats div:first-child {
  padding-left: 0;
  border-left: 0;
}

.r-outcome-stats dt {
  font-family: var(--mono);
  font-size: 9.5px;
  letter-spacing: 0.12em;
  color: var(--muted);
}

.r-outcome-stats dd {
  margin: 8px 0 0;
  font-family: var(--serif);
  font-size: 40px;
  line-height: 1;
}

.r-outcome-stats dd em {
  font-style: normal;
  font-family: var(--sans);
  font-size: 11px;
  color: var(--muted);
  margin-left: 3px;
}

.r-outcomes {
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 30px;
}

.r-outcomes article {
  padding-top: 20px;
  border-top: 1px solid color-mix(in srgb, var(--green-2) 32%, transparent);
}

.r-outcomes__no {
  font-family: var(--mono);
  font-size: 10px;
  color: var(--gold);
}

.r-outcomes h3 {
  font-family: var(--serif);
  font-size: 21px;
  font-weight: 600;
  margin: 12px 0 8px;
}

.r-outcomes p {
  font-size: 12.5px;
  line-height: 1.9;
  color: var(--muted);
}

.r-note {
  margin-top: 40px;
  font-size: 10.5px;
  line-height: 1.8;
  color: var(--muted-2);
  max-width: 820px;
}

/* Responsive ----------------------------------------------------- */
@media (max-width: 1080px) {
  .r-hero__grid,
  .r-bg,
  .r-design {
    gap: 40px;
  }
}

@media (max-width: 960px) {
  .r-hero__grid {
    grid-template-columns: 1fr;
    gap: 40px;
  }
  .r-file {
    max-width: 560px;
  }
  .r-bg,
  .r-design {
    grid-template-columns: 1fr;
  }
  .r-concepts,
  .r-outcomes {
    gap: 22px;
  }
  .r-cases {
    grid-template-columns: 1fr;
  }
}

@media (max-width: 760px) {
  .r-section {
    padding: 68px 0;
  }
  .r-hero {
    padding-bottom: 56px;
  }
  .r-hero h1 {
    font-size: clamp(46px, 12vw, 66px);
  }
  .r-concepts,
  .r-questions,
  .r-outcomes {
    grid-template-columns: 1fr;
    gap: 26px;
  }
  .r-cycle {
    grid-template-columns: 1fr 1fr;
  }
  .r-outcome-stats {
    grid-template-columns: 1fr 1fr;
    gap: 18px;
  }
  .r-outcome-stats div:nth-child(odd) {
    padding-left: 0;
    border-left: 0;
  }
  .r-prose p {
    font-size: 14.5px;
  }
  .r-quote p {
    font-size: 20px;
  }
  .r-report-row {
    grid-template-columns: 1fr;
    gap: 8px;
  }
  .r-report-row__type {
    padding-top: 0;
  }
  .r-report-row__main h3 {
    font-size: 21px;
  }
  .r-report-row__more {
    padding-top: 4px;
  }
  .r-case__body {
    padding: 20px 20px 18px;
  }
}

@media (max-width: 480px) {
  .r-hero h1 {
    font-size: clamp(40px, 12vw, 56px);
  }
  .r-hero__title {
    font-size: 12.5px;
  }
  .r-cycle {
    grid-template-columns: 1fr;
  }
  .r-sources ul {
    grid-template-columns: 1fr;
  }
  .r-file {
    padding: 22px 20px;
  }
  .r-outcome-stats dd {
    font-size: 34px;
  }
}
</style>
