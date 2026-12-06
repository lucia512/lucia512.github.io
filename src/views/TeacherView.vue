<script setup>
import { computed, ref, watch } from 'vue'
import { useRoute } from 'vue-router'
import { teachers, findTeacher, resourceGroups, asset } from '../data/site'
import AppIcon from '../components/AppIcon.vue'
import ResourceCard from '../components/ResourceCard.vue'

const props = defineProps({
  slug: { type: String, required: true },
})

const route = useRoute()

watch(
  () => route.hash,
  (hash) => {
    if (!hash) return
    let tries = 0
    const scrollToHash = () => {
      const target = document.querySelector(hash)
      if (target) {
        const top = window.scrollY + target.getBoundingClientRect().top - 88
        window.scrollTo({ top, behavior: 'smooth' })
        return
      }
      if (tries < 12) {
        tries += 1
        window.setTimeout(scrollToHash, 100)
      }
    }
    window.setTimeout(scrollToHash, 380)
  },
  { immediate: true },
)

const teacher = computed(() => findTeacher(props.slug))
const other = computed(() => teachers.find((t) => t.slug !== props.slug))
const activeGroup = ref('all')

const visibleGroups = computed(() => {
  if (!teacher.value) return []
  return resourceGroups.filter(
    (group) =>
      group.key === 'all' ||
      teacher.value.resources.some((resource) => resource.group === group.key),
  )
})

const filtered = computed(() => {
  if (!teacher.value) return []
  if (activeGroup.value === 'all') return teacher.value.resources
  return teacher.value.resources.filter((resource) => resource.group === activeGroup.value)
})

function countFor(key) {
  if (!teacher.value) return 0
  if (key === 'all') return teacher.value.resources.length
  return teacher.value.resources.filter((resource) => resource.group === key).length
}
</script>

<template>
  <div
    v-if="teacher"
    class="teacher"
    :style="{
      '--accent': teacher.accent,
      '--accent-ink': teacher.accentInk,
      '--soft': teacher.soft,
      '--wash': teacher.wash,
    }"
  >
    <header class="t-hero">
      <div class="wrap">
        <nav class="crumb" aria-label="面包屑">
          <RouterLink to="/">首页</RouterLink>
          <span>/</span>
          <RouterLink to="/research">研究概况</RouterLink>
          <span>/</span>
          <span>{{ teacher.name }}</span>
        </nav>

        <div class="t-hero__grid">
          <div class="t-hero__main">
            <p class="eyebrow" v-reveal>{{ teacher.index }} / 研究课例 · {{ teacher.grade }}{{ teacher.subject }}</p>
            <h1 v-reveal="{ delay: 50 }">{{ teacher.name }}</h1>
            <p class="t-hero__en" v-reveal="{ delay: 80 }">{{ teacher.english }}</p>
            <p class="t-hero__school" v-reveal="{ delay: 100 }">
              <AppIcon name="spark" :size="14" />
              {{ teacher.school }}
            </p>
            <p class="t-hero__intro" v-reveal="{ delay: 140 }">{{ teacher.intro }}</p>
            <div class="t-hero__focus" v-reveal="{ delay: 180 }">
              <span class="t-hero__case">{{ teacher.caseLabel }}</span>
              <span v-for="tag in teacher.focus" :key="tag">{{ tag }}</span>
            </div>
          </div>

          <div class="t-hero__aside" v-reveal="{ delay: 120, y: 26 }">
            <div class="t-hero__cover">
              <img :src="asset(teacher.cover)" :alt="teacher.course.title" />
              <span class="t-hero__cover-label">课例封面 · {{ teacher.pptCount }} 页课件</span>
            </div>
            <blockquote class="t-hero__quote">
              <span class="t-hero__quote-mark" aria-hidden="true">“</span>
              {{ teacher.quote }}
              <cite>—— {{ teacher.quoteSource }}</cite>
            </blockquote>
          </div>
        </div>

        <ul class="t-stats" v-reveal>
          <li v-for="stat in teacher.stats" :key="stat.label">
            <strong>{{ stat.value }}<em>{{ stat.unit }}</em></strong>
            <span>{{ stat.label }}</span>
          </li>
          <li class="t-stats__note">
            <span class="t-stats__tag">{{ teacher.course.subtitle }}</span>
          </li>
        </ul>
      </div>
    </header>

    <section class="t-section">
      <div class="wrap">
        <div class="section-head" v-reveal>
          <span class="section-head__no">01 / 课例概览</span>
          <h2>{{ teacher.course.title }}</h2>
          <p>{{ teacher.course.subtitle }}</p>
        </div>

        <div class="overview">
          <div class="overview__prose" v-reveal>
            <p v-for="paragraph in teacher.course.overview" :key="paragraph">{{ paragraph }}</p>
          </div>

          <aside class="questions" v-reveal="{ delay: 120 }">
            <span class="questions__label">三个驱动问题</span>
            <ol>
              <li v-for="(question, index) in teacher.course.questions" :key="question">
                <span class="questions__no">0{{ index + 1 }}</span>
                <span>{{ question }}</span>
              </li>
            </ol>
            <span class="questions__note">课堂从问题出发，而不是从定义出发。</span>
          </aside>
        </div>

        <ol class="stages" v-reveal>
          <li v-for="(stage, index) in teacher.course.stages" :key="stage.name">
            <span class="stages__no">0{{ index + 1 }}</span>
            <strong>{{ stage.name }}</strong>
            <span>{{ stage.note }}</span>
          </li>
        </ol>

        <aside class="research-lens" v-reveal>
          <div class="research-lens__head">
            <span class="research-lens__label">研究视角</span>
            <span class="research-lens__focus">{{ teacher.caseLabel }} · {{ teacher.researchFocus }}</span>
          </div>
          <p class="research-lens__question">{{ teacher.researchQuestion }}</p>
          <p class="research-lens__note">{{ teacher.researchNote }}</p>
        </aside>
      </div>
    </section>

    <section class="t-section t-section--soft">
      <div class="wrap">
        <div class="section-head" v-reveal>
          <span class="section-head__no">02 / 课堂观察</span>
          <h2>这节课，特别在哪里</h2>
          <p>从教学设计、课堂实录与教学反思中，整理出三个值得被看见的现场，也作为课例研究的观察记录。</p>
        </div>
        <div class="highlights">
          <article
            v-for="(highlight, index) in teacher.course.highlights"
            :key="highlight.title"
            class="highlight"
            v-reveal="{ delay: index * 100 }"
          >
            <span class="highlight__no">0{{ index + 1 }}</span>
            <h3>{{ highlight.title }}</h3>
            <p>{{ highlight.text }}</p>
          </article>
        </div>
      </div>
    </section>

    <section id="resources" class="t-section">
      <div class="wrap">
        <div class="section-head" v-reveal>
          <span class="section-head__no">03 / 课例资源</span>
          <h2>课例材料，在线可看</h2>
          <p>共 {{ teacher.resources.length }} 项过程性资源：教学课件、文档、互动应用、课堂实录与课堂记录。</p>
        </div>

        <div class="filters" role="tablist" aria-label="资源分类">
          <button
            v-for="group in visibleGroups"
            :key="group.key"
            type="button"
            role="tab"
            :aria-selected="activeGroup === group.key"
            class="filter"
            :class="{ 'is-active': activeGroup === group.key }"
            @click="activeGroup = group.key"
          >
            {{ group.label }}
            <span>{{ countFor(group.key) }}</span>
          </button>
        </div>

        <TransitionGroup name="res" tag="div" class="res-grid">
          <ResourceCard
            v-for="resource in filtered"
            :key="resource.id"
            :resource="resource"
            :accent="teacher.accent"
            :soft="teacher.soft"
          />
        </TransitionGroup>

        <p class="res-note">
          <AppIcon name="eye" :size="14" />
          PowerPoint 课件已逐页转换为网页图片，Word 文档已转换为可读网页；所有文档仅支持在线预览，不提供原文件下载。互动应用与课堂实录需要联网。
        </p>
      </div>
    </section>

    <section class="next">
      <div class="wrap next__inner">
        <div class="next__copy" v-reveal>
          <span class="eyebrow">下一个课例</span>
          <h3>{{ other.caseLabel }} · {{ other.name }} · {{ other.course.short }}</h3>
          <p>{{ other.course.description }}</p>
        </div>
        <RouterLink :to="`/teacher/${other.slug}`" class="next__link" v-reveal="{ delay: 80 }">
          <span>
            进入{{ other.caseLabel }} · {{ other.name }}的课堂
            <em>{{ other.grade }} · {{ other.subject }}</em>
          </span>
          <span class="next__arrow">
            <AppIcon name="arrow-up-right" :size="20" />
          </span>
        </RouterLink>
      </div>
    </section>
  </div>

  <div v-else class="not-found wrap">
    <span class="eyebrow">404</span>
    <h1>没有找到这个课例</h1>
    <RouterLink to="/" class="btn">返回首页</RouterLink>
  </div>
</template>

<style scoped>
.teacher {
  --card-accent: var(--accent);
}

.t-hero {
  position: relative;
  padding: 26px 0 0;
  background:
    radial-gradient(circle at 78% 18%, var(--soft), transparent 42%),
    linear-gradient(180deg, var(--wash), var(--paper) 88%);
  overflow: hidden;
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

.t-hero__grid {
  display: grid;
  grid-template-columns: minmax(0, 1.1fr) minmax(0, 0.9fr);
  gap: 64px;
  align-items: center;
}

.t-hero__grid > * {
  min-width: 0;
}

.t-hero__main,
.t-hero__aside {
  min-width: 0;
}

.t-hero__main h1 {
  font-family: var(--serif);
  font-size: clamp(62px, 8vw, 108px);
  line-height: 1;
  letter-spacing: 0.02em;
  margin: 18px 0 8px;
}

.t-hero__en {
  font-family: var(--mono);
  font-size: 10px;
  letter-spacing: 0.34em;
  color: var(--accent);
  margin-bottom: 18px;
}

.t-hero__school {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  padding: 7px 13px;
  border-radius: 999px;
  background: rgba(255, 253, 248, 0.72);
  border: 1px solid var(--line);
  font-size: 12px;
  color: var(--ink-soft);
}

.t-hero__school :deep(.icon) {
  color: var(--accent);
}

.t-hero__intro {
  max-width: 530px;
  margin-top: 22px;
  font-size: 15px;
  line-height: 1.95;
  color: var(--muted);
}

.t-hero__focus {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
  margin-top: 24px;
}

.t-hero__focus span {
  padding: 6px 12px;
  border-radius: 999px;
  background: var(--soft);
  border: 1px solid color-mix(in srgb, var(--accent) 22%, transparent);
  color: var(--accent-ink);
  font-size: 11.5px;
  letter-spacing: 0.03em;
}

.t-hero__focus .t-hero__case {
  background: var(--accent);
  border-color: var(--accent);
  color: #fff;
  font-family: var(--mono);
  font-size: 10.5px;
  letter-spacing: 0.1em;
}

.t-hero__aside {
  display: flex;
  flex-direction: column;
  gap: 22px;
}

.t-hero__cover {
  position: relative;
  width: 100%;
  border-radius: 16px;
  overflow: hidden;
  border: 6px solid var(--paper-3);
  box-shadow: var(--shadow-float);
  transform: rotate(1.2deg);
  transition: transform 0.6s cubic-bezier(0.2, 0.65, 0.3, 1);
}

.t-hero__cover:hover {
  transform: rotate(0deg) translateY(-4px);
}

.t-hero__cover img {
  width: 100%;
  aspect-ratio: 16 / 9;
  object-fit: cover;
}

.t-hero__cover-label {
  position: absolute;
  left: 14px;
  bottom: 12px;
  padding: 5px 11px;
  border-radius: 999px;
  background: rgba(20, 16, 10, 0.62);
  color: rgba(255, 255, 255, 0.9);
  font-size: 10px;
  letter-spacing: 0.05em;
  backdrop-filter: blur(6px);
}

.t-hero__quote {
  position: relative;
  margin: 0;
  padding: 4px 0 0 22px;
  border-left: 2px solid var(--accent);
  font-family: var(--serif);
  font-size: 17px;
  line-height: 1.8;
  color: var(--ink-soft);
}

.t-hero__quote-mark {
  color: var(--accent);
  font-size: 24px;
  margin-right: 2px;
}

.t-hero__quote cite {
  display: block;
  margin-top: 8px;
  font-family: var(--sans);
  font-size: 10.5px;
  font-style: normal;
  letter-spacing: 0.08em;
  color: var(--muted);
}

.t-stats {
  display: grid;
  grid-template-columns: repeat(4, minmax(0, 1fr)) 1.35fr;
  gap: 24px;
  align-items: end;
  margin-top: 52px;
  padding: 26px 0 30px;
  border-top: 1px solid var(--line);
}

.t-stats li {
  display: flex;
  flex-direction: column;
  gap: 3px;
}

.t-stats strong {
  font-family: var(--serif);
  font-size: 38px;
  line-height: 1;
  font-weight: 700;
  color: var(--ink);
}

.t-stats strong em {
  font-style: normal;
  font-family: var(--sans);
  font-size: 12px;
  font-weight: 500;
  color: var(--muted);
  margin-left: 3px;
}

.t-stats span {
  font-size: 11px;
  letter-spacing: 0.06em;
  color: var(--muted);
}

.t-stats__note {
  align-items: flex-end;
  text-align: right;
}

.t-stats__tag {
  display: inline-block;
  padding: 8px 14px;
  border: 1px solid var(--line);
  border-radius: 999px;
  font-family: var(--sans) !important;
  font-size: 11px !important;
  color: var(--accent-ink) !important;
  background: rgba(255, 253, 248, 0.6);
  letter-spacing: 0.02em !important;
}

/* Sections ------------------------------------------------------- */
.t-section {
  padding: 88px 0;
}

.t-section--soft {
  background: var(--wash);
  border-top: 1px solid var(--line);
  border-bottom: 1px solid var(--line);
}

.overview {
  display: grid;
  grid-template-columns: minmax(0, 1.3fr) minmax(0, 0.7fr);
  gap: 64px;
  align-items: start;
}

.overview__prose p {
  font-size: 15.5px;
  line-height: 2.05;
  color: var(--ink-soft);
  margin-bottom: 18px;
}

.overview__prose p:first-child::first-letter {
  float: left;
  font-family: var(--serif);
  font-size: 54px;
  line-height: 0.92;
  padding: 6px 10px 0 0;
  color: var(--accent);
}

.questions {
  padding: 28px 26px 24px;
  background: var(--paper-3);
  border: 1px solid var(--line);
  border-radius: 16px;
  position: relative;
  overflow: hidden;
}

.questions::before {
  content: "";
  position: absolute;
  top: 0;
  left: 0;
  width: 100%;
  height: 3px;
  background: linear-gradient(90deg, var(--accent), transparent);
}

.questions__label {
  font-family: var(--mono);
  font-size: 10px;
  letter-spacing: 0.18em;
  color: var(--muted);
}

.questions ol {
  margin-top: 16px;
}

.questions li {
  display: flex;
  gap: 12px;
  padding: 13px 0;
  border-bottom: 1px dashed var(--line);
  font-size: 13.5px;
  line-height: 1.7;
  color: var(--ink-soft);
}

.questions li:last-child {
  border-bottom: 0;
}

.questions__no {
  font-family: var(--mono);
  font-size: 10px;
  color: var(--accent);
  padding-top: 3px;
}

.questions__note {
  display: block;
  margin-top: 10px;
  font-size: 11px;
  color: var(--muted);
}

.stages {
  display: grid;
  grid-template-columns: repeat(5, minmax(0, 1fr));
  gap: 0;
  margin-top: 58px;
  border-top: 1px solid var(--line);
}

.stages li {
  position: relative;
  padding: 22px 20px 0 0;
  display: flex;
  flex-direction: column;
  gap: 4px;
}

.stages li::before {
  content: "";
  position: absolute;
  top: -3.5px;
  left: 0;
  width: 6px;
  height: 6px;
  border-radius: 50%;
  background: var(--accent);
}

.stages li + li {
  padding-left: 20px;
  border-left: 1px solid var(--line);
}

.stages__no {
  font-family: var(--mono);
  font-size: 9.5px;
  letter-spacing: 0.1em;
  color: var(--muted);
}

.stages strong {
  font-family: var(--serif);
  font-size: 18px;
  font-weight: 600;
  color: var(--ink);
}

.stages li > span:last-child {
  font-size: 11px;
  line-height: 1.7;
  color: var(--muted);
}

/* Research lens -------------------------------------------------- */
.research-lens {
  margin-top: 46px;
  padding: 26px 32px 28px;
  border: 1px solid var(--line);
  border-left: 3px solid var(--accent);
  border-radius: 0 16px 16px 0;
  background: linear-gradient(110deg, var(--wash), var(--paper-3) 72%);
}

.research-lens__head {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 18px;
  margin-bottom: 14px;
}

.research-lens__label {
  font-family: var(--mono);
  font-size: 10px;
  letter-spacing: 0.18em;
  color: var(--muted);
}

.research-lens__focus {
  font-family: var(--mono);
  font-size: 10px;
  letter-spacing: 0.06em;
  color: var(--accent-ink);
}

.research-lens__question {
  font-family: var(--serif);
  font-size: 23px;
  line-height: 1.6;
  color: var(--ink);
  max-width: 900px;
}

.research-lens__note {
  margin-top: 12px;
  max-width: 920px;
  font-size: 13px;
  line-height: 1.95;
  color: var(--muted);
}

/* Highlights ----------------------------------------------------- */
.highlights {
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 30px;
}

.highlight {
  padding-top: 22px;
  border-top: 1px solid color-mix(in srgb, var(--accent) 35%, transparent);
}

.highlight__no {
  font-family: var(--mono);
  font-size: 11px;
  letter-spacing: 0.1em;
  color: var(--accent);
}

.highlight h3 {
  font-family: var(--serif);
  font-size: 25px;
  font-weight: 600;
  margin: 14px 0 12px;
  line-height: 1.4;
}

.highlight p {
  font-size: 13.5px;
  line-height: 1.9;
  color: var(--muted);
}

/* Resources ------------------------------------------------------ */
.res-note {
  display: flex;
  align-items: flex-start;
  gap: 8px;
  margin-top: 34px;
  font-size: 11.5px;
  line-height: 1.8;
  color: var(--muted);
}

.res-note :deep(.icon) {
  margin-top: 3px;
  color: var(--accent);
}

.res-enter-active,
.res-leave-active {
  transition: opacity 0.3s ease, transform 0.3s ease;
}

.res-enter-from,
.res-leave-to {
  opacity: 0;
  transform: translateY(10px);
}

.res-move {
  transition: transform 0.35s ease;
}

/* Next teacher --------------------------------------------------- */
.next {
  padding: 0 0 90px;
}

.next__inner {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 40px;
  padding: 36px 38px;
  border-radius: 20px;
  background: var(--ink);
  color: var(--paper);
  position: relative;
  overflow: hidden;
}

.next__inner::before {
  content: "";
  position: absolute;
  right: 12%;
  top: -80%;
  width: 50%;
  height: 260%;
  background: radial-gradient(circle, rgba(217, 174, 106, 0.16), transparent 62%);
  pointer-events: none;
}

.next__copy {
  position: relative;
}

.next__copy .eyebrow {
  color: rgba(247, 242, 232, 0.5);
}

.next__copy h3 {
  font-family: var(--serif);
  font-size: clamp(24px, 2.6vw, 34px);
  margin: 12px 0 10px;
  font-weight: 600;
}

.next__copy p {
  max-width: 520px;
  font-size: 12.5px;
  line-height: 1.85;
  color: rgba(247, 242, 232, 0.55);
}

.next__link {
  position: relative;
  display: flex;
  align-items: center;
  gap: 18px;
  flex: 0 0 auto;
  padding: 16px 18px 16px 24px;
  border: 1px solid rgba(255, 255, 255, 0.16);
  border-radius: 14px;
  transition: border-color 0.25s ease, background 0.25s ease;
}

.next__link:hover {
  border-color: var(--gold);
  background: rgba(255, 255, 255, 0.04);
}

.next__link span:first-child {
  display: flex;
  flex-direction: column;
  gap: 3px;
  font-family: var(--serif);
  font-size: 16px;
}

.next__link em {
  font-style: normal;
  font-family: var(--sans);
  font-size: 10.5px;
  color: rgba(247, 242, 232, 0.45);
}

.next__arrow {
  display: grid;
  place-items: center;
  width: 42px;
  height: 42px;
  border-radius: 50%;
  background: var(--gold);
  color: var(--ink);
}

.not-found {
  padding: 160px 0;
  display: flex;
  flex-direction: column;
  align-items: flex-start;
  gap: 18px;
}

.not-found h1 {
  font-family: var(--serif);
  font-size: 48px;
}

@media (max-width: 1080px) {
  .t-hero__grid {
    gap: 40px;
  }
  .overview {
    gap: 40px;
  }
}

@media (max-width: 960px) {
  .t-hero {
    padding-top: 12px;
  }
  .t-hero__grid {
    grid-template-columns: 1fr;
    gap: 42px;
  }
  .t-hero__aside {
    max-width: 620px;
  }
  .t-stats {
    grid-template-columns: repeat(4, minmax(0, 1fr));
    gap: 18px;
  }
  .t-stats__note {
    grid-column: 1 / -1;
    align-items: flex-start;
    text-align: left;
  }
  .overview {
    grid-template-columns: 1fr;
  }
  .stages {
    grid-template-columns: repeat(5, minmax(0, 1fr));
  }
  .highlights {
    gap: 22px;
  }
  .next__inner {
    flex-direction: column;
    align-items: flex-start;
  }
  .next__link {
    width: 100%;
    justify-content: space-between;
  }
}

@media (max-width: 760px) {
  .t-section {
    padding: 68px 0;
  }
  .t-hero__main h1 {
    font-size: clamp(56px, 15vw, 80px);
  }
  .stages {
    grid-template-columns: 1fr;
    border-top: 0;
    margin-top: 40px;
  }
  .stages li {
    padding: 16px 0;
    border-top: 1px solid var(--line);
    display: grid;
    grid-template-columns: 44px 1fr;
    grid-template-rows: auto auto;
    column-gap: 12px;
  }
  .stages li + li {
    padding-left: 0;
    border-left: 0;
  }
  .stages li::before {
    display: none;
  }
  .stages__no {
    grid-row: 1 / 3;
    font-size: 11px;
    padding-top: 3px;
  }
  .stages strong {
    font-size: 17px;
  }
  .highlights {
    grid-template-columns: 1fr;
    gap: 32px;
  }
  .highlight h3 {
    font-size: 23px;
  }
  .research-lens {
    padding: 22px 20px 24px;
  }
  .research-lens__head {
    align-items: flex-start;
    flex-direction: column;
    gap: 6px;
  }
  .research-lens__question {
    font-size: 19px;
  }
  .t-stats {
    grid-template-columns: repeat(2, minmax(0, 1fr));
    row-gap: 22px;
  }
  .next {
    padding-bottom: 66px;
  }
  .next__inner {
    padding: 28px 24px;
  }
}

@media (max-width: 480px) {
  .t-stats strong {
    font-size: 32px;
  }
  .t-hero__quote {
    font-size: 16px;
  }
  .questions {
    padding: 22px 18px;
  }
}
</style>
