<script setup>
import { computed, ref } from 'vue'
import { findResource, findTeacher, asset } from '../data/site'
import AppIcon from '../components/AppIcon.vue'
import SlideViewer from '../components/SlideViewer.vue'
import VideoViewer from '../components/VideoViewer.vue'
import FrameViewer from '../components/FrameViewer.vue'
import GalleryViewer from '../components/GalleryViewer.vue'

const props = defineProps({
  id: { type: String, required: true },
})

const resource = computed(() => findResource(props.id))
const teacher = computed(() => (resource.value ? findTeacher(resource.value.teacher) : null))
const isReport = computed(() => resource.value?.teacher === 'reports')
const backTo = computed(() => (isReport.value ? '/reports' : `/teacher/${teacher.value?.slug}`))
const backLabel = computed(() => (isReport.value ? '返回调研报告' : `返回 ${teacher.value?.name}`))
const contextLabel = computed(() => (isReport.value ? '课题资料' : teacher.value?.name || ''))
const viewer = ref(null)

function toggleFullscreen() {
  viewer.value?.toggleFullscreen?.()
}

const kind = computed(() => resource.value?.kind)
</script>

<template>
  <div v-if="resource" class="viewer" :class="`viewer--${kind}`">
    <header class="vbar">
      <RouterLink :to="backTo" class="vbar__back" :aria-label="backLabel">
        <AppIcon name="arrow-left" :size="16" />
        <span class="vbar__back-text">{{ backLabel }}</span>
      </RouterLink>

      <div class="vbar__title">
        <span class="vbar__kicker">{{ contextLabel }} · {{ resource.typeLabel }}</span>
        <strong>{{ resource.title }}</strong>
      </div>

      <div class="vbar__actions">
        <button
          v-if="kind === 'slides'"
          type="button"
          class="vbar__btn"
          aria-label="全屏浏览课件"
          @click="toggleFullscreen"
        >
          <AppIcon name="expand" :size="15" />
          <span>全屏</span>
        </button>
        <a
          v-if="kind === 'doc' || kind === 'app'"
          class="vbar__btn"
          :href="asset(resource.preview)"
          target="_blank"
          rel="noopener"
          aria-label="在新窗口打开"
        >
          <AppIcon name="link" :size="15" />
          <span>新窗口</span>
        </a>
        <a
          v-if="kind === 'video'"
          class="vbar__btn"
          :href="resource.external"
          target="_blank"
          rel="noopener"
          aria-label="在 Bilibili 打开课堂实录"
        >
          <AppIcon name="link" :size="15" />
          <span>Bilibili</span>
        </a>
      </div>
    </header>

    <main class="vbody">
      <SlideViewer
        v-if="kind === 'slides'"
        ref="viewer"
        :slides="resource.slides"
        :thumbs="resource.thumbs"
        :title="resource.title"
      />
      <VideoViewer
        v-else-if="kind === 'video'"
        :src="resource.embed"
        :poster="resource.cover"
        :title="resource.title"
        :external="resource.external"
      />
      <FrameViewer
        v-else-if="kind === 'doc' || kind === 'app'"
        :src="resource.preview"
        :kind="kind"
        :title="resource.title"
      />
      <GalleryViewer
        v-else
        :images="resource.images"
        :title="resource.title"
        :desc="resource.desc"
      />
    </main>
  </div>

  <div v-else class="missing">
    <span class="eyebrow">预览失败</span>
    <h1>没有找到这份资源</h1>
    <p>链接可能已经失效，回到首页重新选择一位老师吧。</p>
    <RouterLink to="/" class="btn">返回首页</RouterLink>
  </div>
</template>

<style scoped>
.viewer {
  position: fixed;
  inset: 0;
  z-index: 100;
  display: flex;
  flex-direction: column;
  background: #0b0907;
  color: var(--paper);
}

.vbar {
  flex: 0 0 auto;
  display: grid;
  grid-template-columns: minmax(0, 1fr) auto minmax(0, 1fr);
  align-items: center;
  gap: 18px;
  height: 64px;
  padding: 0 20px;
  background: #12100c;
  border-bottom: 1px solid rgba(255, 255, 255, 0.08);
  position: relative;
  z-index: 5;
}

.vbar__back {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  justify-self: start;
  height: 36px;
  padding: 0 13px;
  border-radius: 999px;
  border: 1px solid rgba(255, 255, 255, 0.12);
  font-size: 12px;
  color: rgba(255, 253, 248, 0.75);
  transition: border-color 0.2s ease, color 0.2s ease;
}

.vbar__back:hover {
  color: #fff;
  border-color: var(--gold);
}

.vbar__title {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 1px;
  min-width: 0;
  max-width: 56vw;
}

.vbar__kicker {
  font-family: var(--mono);
  font-size: 9.5px;
  letter-spacing: 0.14em;
  color: rgba(255, 253, 248, 0.38);
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
  max-width: 100%;
}

.vbar__title strong {
  font-family: var(--serif);
  font-size: 15px;
  font-weight: 600;
  letter-spacing: 0.02em;
  color: rgba(255, 253, 248, 0.92);
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
  max-width: 100%;
}

.vbar__actions {
  display: flex;
  align-items: center;
  gap: 8px;
  justify-self: end;
}

.vbar__btn {
  display: inline-flex;
  align-items: center;
  gap: 7px;
  height: 36px;
  padding: 0 13px;
  border-radius: 999px;
  border: 1px solid rgba(255, 255, 255, 0.12);
  color: rgba(255, 253, 248, 0.72);
  font-size: 11.5px;
  transition: background 0.2s ease, border-color 0.2s ease, color 0.2s ease;
}

.vbar__btn:hover {
  background: rgba(255, 255, 255, 0.06);
  border-color: var(--gold);
  color: #fff;
}

.vbody {
  flex: 1;
  min-height: 0;
  position: relative;
}

.viewer--doc {
  background: #fffdf8;
}

.viewer--app {
  background: #f5f5f7;
}

.viewer--video {
  background: #080b0a;
}

.viewer--gallery {
  background: #efe7d7;
  color: var(--ink);
}

.viewer--gallery .vbody {
  overflow-y: auto;
  -webkit-overflow-scrolling: touch;
}

.viewer--gallery .vbar__title strong,
.viewer--gallery .vbar__kicker,
.viewer--gallery .vbar__btn,
.viewer--gallery .vbar__back {
  color: rgba(255, 253, 248, 0.8);
}

.missing {
  min-height: 100vh;
  display: flex;
  flex-direction: column;
  align-items: flex-start;
  justify-content: center;
  gap: 18px;
  padding: 0 10vw;
  background: var(--paper);
}

.missing h1 {
  font-family: var(--serif);
  font-size: clamp(38px, 5vw, 60px);
}

.missing p {
  color: var(--muted);
}

@media (max-width: 860px) {
  .vbar {
    height: 56px;
    padding: 0 10px;
    gap: 8px;
    grid-template-columns: auto minmax(0, 1fr) auto;
  }

  .vbar__back {
    width: 36px;
    padding: 0;
    justify-content: center;
  }

  .vbar__back-text {
    display: none;
  }

  .vbar__title {
    align-items: flex-start;
    max-width: none;
  }

  .vbar__kicker {
    font-size: 8.5px;
  }

  .vbar__title strong {
    font-size: 12.5px;
    max-width: 100%;
  }

  .vbar__btn {
    width: 34px;
    padding: 0;
    justify-content: center;
  }

  .vbar__btn span {
    display: none;
  }

  .vbody {
    height: calc(100vh - 56px);
  }
}
</style>
