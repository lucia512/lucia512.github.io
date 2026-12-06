<script setup>
import { teachers, siteStats, asset } from '../data/site'
import { research } from '../data/research'
import AppIcon from '../components/AppIcon.vue'

const tickerItems = ['生成式 AI', 'AI 幻觉', '信息核验', '算法偏见', '数据公平', 'AI 伦理', '课例研究', '负责任使用']

const docCount = teachers.reduce(
  (total, teacher) => total + teacher.resources.filter((resource) => resource.kind === 'doc').length,
  0,
)
const recordCount = teachers.reduce(
  (total, teacher) =>
    total + (teacher.resources.find((resource) => resource.kind === 'gallery')?.images.length || 0),
  0,
)

function goCourses(event) {
  event.preventDefault()
  document.getElementById('courses')?.scrollIntoView({ behavior: 'smooth', block: 'start' })
}

const thread = [
  {
    title: '辨识 · 看见局限',
    text: 'AI 会望文生义、会编造、会算错。先用找茬、查证、验算，把「AI 也会错」变成学生的亲身经验。',
    who: '课例一 · 杨来颜',
  },
  {
    title: '解释 · 追问公平',
    text: 'AI 的判断来自数据。用文生图与对比实验，看见偏见如何被数据塑造，又如何被人的选择放大。',
    who: '课例二 · 刘芳',
  },
  {
    title: '行动 · 学会负责',
    text: '从「会用」到「会用对」：保留质疑、核验证据、理解他人，做负责任的 AI 使用者。',
    who: '研究落点',
  },
]
</script>

<template>
  <div class="home">
    <section class="hero">
      <div class="wrap hero__grid">
        <div class="hero__copy">
          <p class="eyebrow" v-reveal>中小学信息科技 · 生成式 AI 伦理素养培育 · 实践研究</p>
          <h1 v-reveal="{ delay: 60 }">
            <span class="hero__line">让 <em>AI</em> 伦理</span>
            <span class="hero__line">长在课堂里</span>
          </h1>
          <p class="hero__lede" v-reveal="{ delay: 120 }">
            「{{ research.title }}」以两节研究课为支点，把 AI 幻觉、算法偏见等抽象议题，变成学生可观察、可验证、可反思的课堂实践。
          </p>
          <div class="hero__actions" v-reveal="{ delay: 180 }">
            <RouterLink to="/research" class="btn">
              查看研究概况
              <AppIcon name="arrow-right" :size="16" />
            </RouterLink>
            <a href="#courses" class="btn btn--ghost" @click="goCourses">
              进入研究课例
              <AppIcon name="arrow-down" :size="16" />
            </a>
          </div>
          <ul class="hero__stats" v-reveal="{ delay: 240 }">
            <li v-for="stat in siteStats" :key="stat.label">
              <strong>{{ stat.value }}</strong>
              <span>{{ stat.label }}</span>
            </li>
          </ul>
        </div>

        <div class="hero__art" v-reveal="{ delay: 150, y: 30 }">
          <div class="stack">
            <RouterLink
              :to="`/teacher/${teachers[0].slug}`"
              class="stack__card stack__card--a"
              :aria-label="`进入课例一：${teachers[0].name} 的课堂`"
            >
              <img :src="asset(teachers[0].cardCover)" :alt="teachers[0].course.title" />
              <div class="stack__caption">
                <span class="stack__no">01</span>
                <div>
                  <strong>课例一 · {{ teachers[0].name }}</strong>
                  <span>{{ teachers[0].course.short }}</span>
                </div>
              </div>
            </RouterLink>

            <RouterLink
              :to="`/teacher/${teachers[1].slug}`"
              class="stack__card stack__card--b"
              :aria-label="`进入课例二：${teachers[1].name} 的课堂`"
            >
              <img :src="asset(teachers[1].cardCover)" :alt="teachers[1].course.title" />
              <div class="stack__caption">
                <span class="stack__no">02</span>
                <div>
                  <strong>课例二 · {{ teachers[1].name }}</strong>
                  <span>{{ teachers[1].course.short }}</span>
                </div>
              </div>
            </RouterLink>

            <span class="float-chip float-chip--1">AI 幻觉</span>
            <span class="float-chip float-chip--2">信息核验</span>
            <span class="float-chip float-chip--3">算法偏见</span>

            <div class="stamp">
              <span>两个课例</span>
              <span>一条主线</span>
            </div>
          </div>
        </div>
      </div>
    </section>

    <div class="ticker" aria-hidden="true">
      <div class="ticker__track">
        <span v-for="round in 2" :key="round" class="ticker__group">
          <template v-for="item in tickerItems" :key="`${round}-${item}`">
            {{ item }}
            <i>✦</i>
          </template>
        </span>
      </div>
    </div>

    <section id="courses" class="courses">
      <div class="wrap">
        <div class="section-head" v-reveal>
          <span class="section-head__no">01 / 研究课例</span>
          <h2>两节研究课<br />回答同一个问题</h2>
          <p>
            一节从「AI 会出错」出发，一节走向「AI 有偏见」。两个课例分别回应课题的研究问题，也共同指向「看懂 AI、负责使用」的伦理素养。
          </p>
        </div>

        <div class="course-grid">
          <RouterLink
            v-for="(teacher, index) in teachers"
            :key="teacher.slug"
            :to="`/teacher/${teacher.slug}`"
            class="course-card"
            :style="{
              '--accent': teacher.accent,
              '--accent-ink': teacher.accentInk,
              '--soft': teacher.soft,
            }"
            v-reveal="{ delay: index * 120 }"
          >
            <div class="course-card__media">
              <img :src="asset(teacher.cardCover)" :alt="teacher.course.title" loading="lazy" />
              <span class="course-card__index">{{ teacher.index }}</span>
              <span class="course-card__meta">{{ teacher.caseLabel }} · {{ teacher.grade }}</span>
            </div>
            <div class="course-card__body">
              <div class="course-card__who">
                <span class="course-card__avatar">{{ teacher.name[0] }}</span>
                <div>
                  <strong>{{ teacher.name }}</strong>
                  <span>{{ teacher.school }}</span>
                </div>
              </div>
              <h3>{{ teacher.course.title }}</h3>
              <p class="course-card__focus">研究聚焦 · {{ teacher.researchFocus }}</p>
              <p class="course-card__desc">{{ teacher.course.description }}</p>
              <div class="course-card__tags">
                <span v-for="tag in teacher.focus" :key="tag">{{ tag }}</span>
              </div>
              <div class="course-card__go">
                <span>进入{{ teacher.caseLabel }} · {{ teacher.name }}的课堂</span>
                <span class="course-card__arrow">
                  <AppIcon name="arrow-right" :size="17" />
                </span>
              </div>
            </div>
          </RouterLink>
        </div>
      </div>
    </section>

    <section class="thread">
      <span class="thread__mark" aria-hidden="true">辨</span>
      <div class="wrap thread__grid">
        <div class="thread__intro" v-reveal>
          <p class="eyebrow eyebrow--light">02 / 研究路径</p>
          <h2>先看见局限，<br />再追问公平。</h2>
          <p>
            课题以两节课例为支点，形成「辨识—解释—行动」的课堂路径：先让学生看见 AI 会出错，再理解偏见如何被数据塑造，最后把判断权交还给学生。
          </p>
          <RouterLink to="/research" class="thread__link">
            查看完整研究设计
            <AppIcon name="arrow-right" :size="15" />
          </RouterLink>
        </div>
        <ol class="thread__steps">
          <li v-for="(item, index) in thread" :key="item.title" v-reveal="{ delay: index * 110 }">
            <span class="thread__no">0{{ index + 1 }}</span>
            <h3>{{ item.title }}</h3>
            <p>{{ item.text }}</p>
            <span class="thread__who">{{ item.who }}</span>
          </li>
        </ol>
      </div>
    </section>

    <section class="voices">
      <div class="wrap">
        <div class="section-head" v-reveal>
          <span class="section-head__no">03 / 研究者的声音</span>
          <h2>课堂，是研究发生的地方</h2>
          <p>两位执教教师的教学反思摘录。研究不止于设计，也发生在每一次课堂之后。</p>
        </div>
        <div class="voices__grid">
          <figure v-for="teacher in teachers" :key="teacher.slug" class="voice" v-reveal>
            <span class="voice__mark" aria-hidden="true">“</span>
            <blockquote>{{ teacher.quote }}</blockquote>
            <figcaption>
              <span class="voice__name">{{ teacher.name }}</span>
              <span class="voice__from">{{ teacher.school }} · {{ teacher.quoteSource }}</span>
            </figcaption>
          </figure>
        </div>
      </div>
    </section>

    <section class="dossier">
      <div class="wrap dossier__inner">
        <div class="dossier__copy" v-reveal>
          <p class="eyebrow">04 / 课题档案</p>
          <h2>从两节课例，<br />到一条可迁移的课堂路径。</h2>
          <p>
            课题以课例研究的方式，记录设计、试教、研讨与修订的完整过程。这里呈现的不是结论，而是一段正在发生的课堂实践。
          </p>
          <RouterLink to="/research" class="dossier__link">
            查看研究概况
            <AppIcon name="arrow-up-right" :size="15" />
          </RouterLink>
        </div>
        <dl class="dossier__facts" v-reveal="{ delay: 100 }">
          <div>
            <dt>研究课例</dt>
            <dd>2<em>节</em></dd>
          </div>
          <div>
            <dt>过程文档</dt>
            <dd>{{ docCount }}<em>份</em></dd>
          </div>
          <div>
            <dt>课堂记录</dt>
            <dd>{{ recordCount }}<em>份</em></dd>
          </div>
        </dl>
      </div>
    </section>
  </div>
</template>

<style scoped>
.hero {
  position: relative;
  padding: 76px 0 78px;
  overflow: hidden;
}

.hero__grid {
  display: grid;
  grid-template-columns: minmax(0, 1.02fr) minmax(0, 0.98fr);
  gap: 40px;
  align-items: center;
}

.hero__copy h1 {
  font-family: var(--serif);
  font-size: clamp(54px, 7.4vw, 104px);
  line-height: 1.02;
  letter-spacing: -0.03em;
  margin: 24px 0 26px;
}

.hero__line {
  display: block;
}

.hero__copy h1 em {
  position: relative;
  display: inline-block;
  font-family: var(--sans);
  font-style: normal;
  font-weight: 800;
  letter-spacing: -0.05em;
  color: var(--gold-deep);
  z-index: 0;
}

.hero__copy h1 em::after {
  content: "";
  position: absolute;
  left: -5%;
  right: -5%;
  bottom: 6%;
  height: 16px;
  background: var(--gold-soft);
  border-radius: 999px;
  transform: rotate(-1.2deg);
  z-index: -1;
}

.hero__lede {
  max-width: 500px;
  font-size: 15.5px;
  line-height: 1.95;
  color: var(--muted);
}

.hero__actions {
  display: flex;
  flex-wrap: wrap;
  gap: 12px;
  margin-top: 30px;
}

.hero__stats {
  display: grid;
  grid-template-columns: repeat(4, minmax(0, 1fr));
  gap: 18px;
  margin-top: 46px;
  padding-top: 24px;
  border-top: 1px solid var(--line);
  max-width: 520px;
}

.hero__stats li {
  display: flex;
  flex-direction: column;
  gap: 2px;
}

.hero__stats strong {
  font-family: var(--serif);
  font-size: 31px;
  line-height: 1;
  font-weight: 700;
  color: var(--ink);
}

.hero__stats span {
  font-size: 11px;
  letter-spacing: 0.06em;
  color: var(--muted);
}

/* Hero artwork --------------------------------------------------- */
.hero__art {
  position: relative;
  min-height: 548px;
}

.hero__art::before {
  content: "";
  position: absolute;
  inset: 4% 0 2% 4%;
  background-image: radial-gradient(rgba(120, 95, 50, 0.16) 1px, transparent 1px);
  background-size: 20px 20px;
  mask-image: radial-gradient(circle at 60% 50%, #000 0%, transparent 68%);
  opacity: 0.75;
}

.stack {
  position: absolute;
  inset: 0;
}

.stack__card {
  position: absolute;
  width: 79%;
  overflow: hidden;
  border-radius: 16px;
  border: 6px solid var(--paper-3);
  background: var(--paper-3);
  box-shadow: var(--shadow-float);
  transition: transform 0.6s cubic-bezier(0.2, 0.65, 0.3, 1), box-shadow 0.6s ease;
}

.stack__card img {
  width: 100%;
  aspect-ratio: 16 / 9;
  object-fit: cover;
}

.stack__card--a {
  top: 2%;
  left: 0;
  transform: rotate(-5deg);
  z-index: 2;
}

.stack__card--b {
  right: 0;
  bottom: 5%;
  transform: rotate(3.4deg);
  z-index: 3;
}

.stack__card:hover {
  transform: rotate(0deg) translateY(-5px) scale(1.015);
  z-index: 5;
}

.stack__caption {
  position: absolute;
  top: 13px;
  left: 13px;
  display: flex;
  align-items: center;
  gap: 10px;
  padding: 8px 13px 8px 11px;
  border-radius: 10px;
  background: rgba(255, 253, 248, 0.94);
  border: 1px solid rgba(120, 95, 50, 0.14);
  box-shadow: 0 12px 28px -20px rgba(40, 30, 10, 0.6);
  color: var(--ink);
  backdrop-filter: blur(6px);
}

.stack__no {
  font-family: var(--serif);
  font-size: 20px;
  color: var(--gold-deep);
  line-height: 1;
}

.stack__caption div {
  display: flex;
  flex-direction: column;
  gap: 1px;
  line-height: 1.25;
}

.stack__caption strong {
  font-family: var(--serif);
  font-size: 13.5px;
  font-weight: 600;
  letter-spacing: 0.03em;
}

.stack__caption span:last-child {
  font-size: 9.5px;
  color: var(--muted);
  max-width: 150px;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}

.float-chip {
  position: absolute;
  z-index: 4;
  display: inline-flex;
  align-items: center;
  height: 34px;
  padding: 0 15px;
  border-radius: 999px;
  background: rgba(255, 253, 248, 0.92);
  border: 1px solid var(--line);
  box-shadow: 0 14px 30px -22px rgba(48, 36, 14, 0.7);
  font-size: 12px;
  letter-spacing: 0.04em;
  color: var(--ink-soft);
  backdrop-filter: blur(6px);
  animation: float-y 6.5s ease-in-out infinite alternate;
}

.float-chip::before {
  content: "";
  width: 6px;
  height: 6px;
  border-radius: 50%;
  margin-right: 8px;
  background: var(--gold);
}

.float-chip--1 {
  top: -3%;
  right: 6%;
}

.float-chip--2 {
  top: 45%;
  left: -5%;
  animation-delay: -2.2s;
}

.float-chip--3 {
  bottom: 23%;
  right: -5%;
  animation-delay: -4.1s;
}

.float-chip--2::before {
  background: var(--green-2);
}

.float-chip--3::before {
  background: #b4573f;
}

.stamp {
  position: absolute;
  left: 3%;
  bottom: -2%;
  z-index: 4;
  display: grid;
  place-content: center;
  gap: 2px;
  width: 104px;
  height: 104px;
  border-radius: 50%;
  border: 1px solid var(--line-strong);
  background: rgba(247, 242, 232, 0.9);
  color: var(--muted);
  font-family: var(--serif);
  font-size: 14px;
  letter-spacing: 0.08em;
  text-align: center;
  transform: rotate(-9deg);
  backdrop-filter: blur(4px);
}

/* Ticker --------------------------------------------------------- */
.ticker {
  overflow: hidden;
  border-top: 1px solid var(--line);
  border-bottom: 1px solid var(--line);
  background: rgba(255, 253, 248, 0.4);
}

.ticker__track {
  display: flex;
  width: max-content;
  animation: ticker 34s linear infinite;
}

.ticker__track:hover {
  animation-play-state: paused;
}

.ticker__group {
  display: inline-flex;
  align-items: center;
  gap: 30px;
  padding: 14px 30px 14px 30px;
  font-family: var(--serif);
  font-size: 14px;
  letter-spacing: 0.12em;
  color: var(--muted);
  white-space: nowrap;
}

.ticker__group i {
  font-style: normal;
  color: var(--gold);
  font-size: 10px;
}

/* Courses -------------------------------------------------------- */
.courses {
  padding: 96px 0 104px;
}

.course-grid {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 28px;
}

.course-card {
  display: flex;
  flex-direction: column;
  overflow: hidden;
  border-radius: 22px;
  background: var(--paper-3);
  border: 1px solid var(--line);
  transition: transform 0.4s ease, box-shadow 0.4s ease, border-color 0.4s ease;
}

.course-card:hover {
  transform: translateY(-8px);
  border-color: var(--accent);
  box-shadow: 0 40px 70px -50px rgba(48, 36, 14, 0.55);
}

.course-card__media {
  position: relative;
  overflow: hidden;
  aspect-ratio: 16 / 9;
  background: var(--soft);
}

.course-card__media::after {
  content: "";
  position: absolute;
  left: 0;
  right: 0;
  bottom: 0;
  height: 50%;
  background: linear-gradient(transparent, rgba(10, 8, 5, 0.58));
  pointer-events: none;
}

.course-card__media img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  transition: transform 0.9s cubic-bezier(0.2, 0.65, 0.3, 1);
}

.course-card:hover .course-card__media img {
  transform: scale(1.035);
}

.course-card__index {
  position: absolute;
  z-index: 1;
  left: 20px;
  bottom: 10px;
  font-family: var(--serif);
  font-size: 64px;
  line-height: 1;
  color: rgba(255, 255, 255, 0.94);
  text-shadow: 0 4px 24px rgba(0, 0, 0, 0.45);
}

.course-card__meta {
  position: absolute;
  z-index: 1;
  top: 16px;
  right: 16px;
  padding: 6px 12px;
  border-radius: 999px;
  background: rgba(22, 18, 12, 0.6);
  color: rgba(255, 255, 255, 0.9);
  font-size: 11px;
  letter-spacing: 0.06em;
  backdrop-filter: blur(6px);
}

.course-card__body {
  display: flex;
  flex: 1;
  flex-direction: column;
  gap: 14px;
  padding: 26px 28px 24px;
}

.course-card__who {
  display: flex;
  align-items: center;
  gap: 12px;
}

.course-card__avatar {
  display: grid;
  place-items: center;
  width: 42px;
  height: 42px;
  border-radius: 50%;
  background: var(--soft);
  border: 1px solid color-mix(in srgb, var(--accent) 40%, transparent);
  color: var(--accent-ink);
  font-family: var(--serif);
  font-size: 18px;
}

.course-card__who div {
  display: flex;
  flex-direction: column;
  gap: 1px;
}

.course-card__who strong {
  font-family: var(--serif);
  font-size: 17px;
  letter-spacing: 0.06em;
}

.course-card__who span:last-child {
  font-size: 11px;
  color: var(--muted);
}

.course-card__body h3 {
  font-family: var(--serif);
  font-size: clamp(26px, 2.5vw, 33px);
  line-height: 1.3;
  letter-spacing: -0.01em;
}

.course-card__focus {
  font-family: var(--mono);
  font-size: 10px;
  letter-spacing: 0.08em;
  color: var(--accent-ink);
}

.course-card__desc {
  display: -webkit-box;
  -webkit-line-clamp: 3;
  -webkit-box-orient: vertical;
  overflow: hidden;
  font-size: 13.5px;
  line-height: 1.85;
  color: var(--muted);
}

.course-card__tags {
  display: flex;
  flex-wrap: wrap;
  gap: 7px;
}

.course-card__tags span {
  padding: 5px 10px;
  border-radius: 999px;
  background: var(--soft);
  color: var(--accent-ink);
  font-size: 11px;
  letter-spacing: 0.04em;
}

.course-card__go {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-top: auto;
  padding-top: 18px;
  border-top: 1px dashed var(--line);
  font-size: 13px;
  font-weight: 600;
  color: var(--accent-ink);
}

.course-card__arrow {
  display: grid;
  place-items: center;
  width: 38px;
  height: 38px;
  border-radius: 50%;
  border: 1px solid var(--line);
  color: var(--accent-ink);
  transition: background 0.3s ease, color 0.3s ease, transform 0.3s ease;
}

.course-card:hover .course-card__arrow {
  background: var(--accent);
  border-color: var(--accent);
  color: #fff;
  transform: translateX(3px);
}

/* Thread --------------------------------------------------------- */
.thread {
  position: relative;
  overflow: hidden;
  background: var(--green);
  color: #f3ecdc;
  padding: 100px 0 104px;
}

.thread::before {
  content: "";
  position: absolute;
  inset: 0;
  background:
    radial-gradient(circle at 12% 18%, rgba(217, 174, 106, 0.12), transparent 34%),
    radial-gradient(circle at 88% 90%, rgba(255, 255, 255, 0.06), transparent 40%);
}

.thread__mark {
  position: absolute;
  right: -30px;
  bottom: -150px;
  font-family: var(--serif);
  font-size: 480px;
  line-height: 1;
  color: rgba(255, 255, 255, 0.035);
  pointer-events: none;
}

.thread__grid {
  position: relative;
  display: grid;
  grid-template-columns: 0.86fr 1.34fr;
  gap: 70px;
  align-items: start;
}

.eyebrow--light {
  color: rgba(243, 236, 220, 0.55);
}

.thread__intro h2 {
  font-family: var(--serif);
  font-size: clamp(36px, 4vw, 54px);
  line-height: 1.24;
  margin: 20px 0 22px;
  letter-spacing: -0.015em;
}

.thread__intro > p {
  max-width: 390px;
  font-size: 13.5px;
  line-height: 1.95;
  color: rgba(243, 236, 220, 0.62);
}

.thread__link {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  margin-top: 30px;
  padding-bottom: 4px;
  border-bottom: 1px solid rgba(217, 174, 106, 0.5);
  font-size: 12.5px;
  color: var(--gold-soft);
}

.thread__steps {
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 28px;
}

.thread__steps li {
  padding-top: 20px;
  border-top: 1px solid rgba(255, 255, 255, 0.16);
}

.thread__no {
  font-family: var(--mono);
  font-size: 11px;
  letter-spacing: 0.12em;
  color: var(--gold-soft);
}

.thread__steps h3 {
  font-family: var(--serif);
  font-size: 23px;
  margin: 12px 0 10px;
  font-weight: 600;
}

.thread__steps p {
  font-size: 12.5px;
  line-height: 1.9;
  color: rgba(243, 236, 220, 0.62);
}

.thread__who {
  display: block;
  margin-top: 16px;
  font-size: 10px;
  letter-spacing: 0.06em;
  color: rgba(243, 236, 220, 0.38);
}

/* Voices --------------------------------------------------------- */
.voices {
  padding: 92px 0 100px;
}

.voices__grid {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 0;
}

.voice {
  margin: 0;
  padding: 10px 54px;
  position: relative;
}

.voice:first-child {
  padding-left: 0;
  border-right: 1px solid var(--line);
}

.voice:last-child {
  padding-right: 0;
}

.voice__mark {
  font-family: var(--serif);
  font-size: 68px;
  line-height: 0.7;
  color: var(--gold);
  display: block;
  height: 34px;
}

.voice blockquote {
  margin: 14px 0 24px;
  font-family: var(--serif);
  font-size: clamp(20px, 2.1vw, 26px);
  line-height: 1.75;
  color: var(--ink-soft);
  letter-spacing: 0.01em;
}

.voice figcaption {
  display: flex;
  flex-direction: column;
  gap: 3px;
}

.voice__name {
  font-family: var(--serif);
  font-size: 16px;
  letter-spacing: 0.08em;
}

.voice__from {
  font-size: 11px;
  color: var(--muted);
}

/* Dossier -------------------------------------------------------- */
.dossier {
  padding: 0 0 96px;
}

.dossier__inner {
  position: relative;
  display: grid;
  grid-template-columns: 1.15fr 0.85fr;
  gap: 60px;
  align-items: center;
  padding: 46px 48px;
  border-radius: 24px;
  border: 1px solid var(--line);
  background:
    radial-gradient(circle at 88% 12%, rgba(176, 124, 47, 0.14), transparent 38%),
    linear-gradient(120deg, #f0e4cd, #fbf5e9 64%);
  overflow: hidden;
}

.dossier__inner::after {
  content: "研";
  position: absolute;
  right: -10px;
  bottom: -54px;
  font-family: var(--serif);
  font-size: 210px;
  line-height: 1;
  color: rgba(120, 86, 30, 0.06);
  pointer-events: none;
}

.dossier__copy {
  position: relative;
  z-index: 1;
}

.dossier__copy h2 {
  font-family: var(--serif);
  font-size: clamp(28px, 3vw, 40px);
  line-height: 1.32;
  margin: 16px 0 14px;
  letter-spacing: -0.01em;
}

.dossier__copy > p {
  max-width: 520px;
  font-size: 13px;
  line-height: 1.9;
  color: var(--muted);
}

.dossier__link {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  margin-top: 22px;
  padding-bottom: 4px;
  border-bottom: 1px solid var(--gold);
  font-size: 12.5px;
  font-weight: 600;
  color: var(--gold-deep);
}

.dossier__facts {
  position: relative;
  z-index: 1;
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 16px;
  margin: 0;
}

.dossier__facts div {
  padding-left: 18px;
  border-left: 1px solid rgba(120, 86, 30, 0.22);
}

.dossier__facts dt {
  font-family: var(--mono);
  font-size: 9.5px;
  letter-spacing: 0.12em;
  color: var(--muted);
}

.dossier__facts dd {
  margin: 8px 0 0;
  font-family: var(--serif);
  font-size: 40px;
  line-height: 1;
  color: var(--ink);
}

.dossier__facts dd em {
  font-style: normal;
  font-family: var(--sans);
  font-size: 11px;
  color: var(--muted);
  margin-left: 3px;
}

@media (max-width: 1080px) {
  .hero__art {
    min-height: 500px;
  }
  .hero__lede {
    font-size: 14.5px;
  }
  .thread__grid {
    gap: 40px;
  }
}

@media (max-width: 960px) {
  .hero {
    padding-top: 54px;
  }
  .hero__grid {
    grid-template-columns: 1fr;
    gap: 54px;
  }
  .hero__art {
    min-height: 480px;
    max-width: 640px;
    width: 100%;
    margin: 0 auto;
  }
  .hero__copy h1 {
    font-size: clamp(56px, 12vw, 88px);
  }
  .course-grid {
    grid-template-columns: 1fr;
  }
  .thread__grid {
    grid-template-columns: 1fr;
    gap: 48px;
  }
  .thread__intro > p {
    max-width: 100%;
  }
  .dossier__inner {
    grid-template-columns: 1fr;
    gap: 34px;
    padding: 36px 30px;
  }
  .voices__grid {
    grid-template-columns: 1fr;
    gap: 44px;
  }
  .voice,
  .voice:first-child,
  .voice:last-child {
    padding: 0;
    border-right: 0;
  }
}

@media (max-width: 700px) {
  .hero__stats {
    grid-template-columns: repeat(2, minmax(0, 1fr));
    gap: 16px 20px;
  }
  .hero__art {
    min-height: 380px;
  }
  .float-chip {
    height: 30px;
    font-size: 11px;
    padding: 0 12px;
  }
  .stamp {
    width: 82px;
    height: 82px;
    font-size: 11px;
  }
  .course-card__body {
    padding: 22px 22px 20px;
  }
  .thread {
    padding: 72px 0;
  }
  .thread__steps {
    grid-template-columns: 1fr;
    gap: 34px;
  }
  .thread__mark {
    font-size: 300px;
  }
  .courses {
    padding: 70px 0 76px;
  }
  .voices {
    padding: 68px 0;
  }
  .dossier {
    padding-bottom: 70px;
  }
  .dossier__facts dd {
    font-size: 32px;
  }
}

@media (max-width: 480px) {
  .hero__copy h1 {
    font-size: clamp(46px, 13vw, 66px);
  }
  .hero__art {
    min-height: 320px;
  }
  .stack__card {
    width: 84%;
    border-width: 4px;
  }
  .stack__caption strong {
    font-size: 13px;
  }
  .stamp {
    display: none;
  }
  .float-chip--2 {
    left: 0;
  }
  .float-chip--3 {
    right: 0;
  }
}
</style>


