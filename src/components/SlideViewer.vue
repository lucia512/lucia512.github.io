<script setup>
import { computed, nextTick, onMounted, onUnmounted, ref, watch } from 'vue'
import { asset } from '../data/site'
import AppIcon from './AppIcon.vue'

const props = defineProps({
  slides: { type: Array, required: true },
  thumbs: { type: Array, required: true },
  title: { type: String, default: '' },
})

const index = ref(0)
const stage = ref(null)
const thumbEls = ref([])
const isFull = ref(false)
const count = computed(() => props.slides.length)

function pad(value) {
  return String(value).padStart(2, '0')
}

function go(next) {
  index.value = Math.min(Math.max(next, 0), count.value - 1)
}

function prev() {
  go(index.value - 1)
}

function next() {
  go(index.value + 1)
}

function onKey(event) {
  const tag = document.activeElement?.tagName
  if (tag === 'INPUT' || tag === 'TEXTAREA' || tag === 'SELECT') return
  if (event.key === 'ArrowRight' || event.key === 'PageDown') {
    event.preventDefault()
    next()
  } else if (event.key === 'ArrowLeft' || event.key === 'PageUp') {
    event.preventDefault()
    prev()
  } else if (event.key === 'Home') {
    event.preventDefault()
    go(0)
  } else if (event.key === 'End') {
    event.preventDefault()
    go(count.value - 1)
  }
}

async function toggleFullscreen() {
  try {
    if (!document.fullscreenElement) {
      await stage.value?.requestFullscreen()
    } else {
      await document.exitFullscreen()
    }
  } catch (error) {
    /* fullscreen can be blocked by the browser; keep the page usable */
  }
}

function onFullscreenChange() {
  isFull.value = Boolean(document.fullscreenElement)
}

let startX = null
function onPointerDown(event) {
  startX = event.clientX
}
function onPointerUp(event) {
  if (startX === null) return
  const delta = event.clientX - startX
  startX = null
  if (Math.abs(delta) > 56) {
    if (delta < 0) next()
    else prev()
  }
}

watch(
  index,
  (value) => {
    const neighbours = [props.slides[value - 1], props.slides[value + 1]].filter(Boolean)
    neighbours.forEach((src) => {
      const image = new Image()
      image.src = asset(src)
    })
    nextTick(() => {
      const node = thumbEls.value?.[value]
      node?.scrollIntoView({ block: 'nearest', inline: 'nearest', behavior: 'smooth' })
    })
  },
  { immediate: true },
)

onMounted(() => {
  window.addEventListener('keydown', onKey)
  document.addEventListener('fullscreenchange', onFullscreenChange)
})

onUnmounted(() => {
  window.removeEventListener('keydown', onKey)
  document.removeEventListener('fullscreenchange', onFullscreenChange)
})

defineExpose({ toggleFullscreen })
</script>

<template>
  <div class="sv">
    <div
      ref="stage"
      class="sv__stage"
      @pointerdown="onPointerDown"
      @pointerup="onPointerUp"
    >
      <div
        class="sv__bg"
        :style="{ backgroundImage: `url(${asset(slides[index])})` }"
        aria-hidden="true"
      ></div>

      <button class="sv__nav sv__nav--prev" type="button" aria-label="上一页" :disabled="index === 0" @click="prev">
        <AppIcon name="chevron-left" :size="22" />
      </button>

      <Transition name="fade" mode="out-in">
        <img
          :key="index"
          class="sv__img"
          :src="asset(slides[index])"
          :alt="`${title} 第 ${index + 1} 页`"
          draggable="false"
        />
      </Transition>

      <button class="sv__nav sv__nav--next" type="button" aria-label="下一页" :disabled="index === count - 1" @click="next">
        <AppIcon name="chevron-right" :size="22" />
      </button>

      <div class="sv__hud">
        <span class="sv__counter">
          <b>{{ pad(index + 1) }}</b>
          <span>/ {{ pad(count) }}</span>
        </span>
        <span class="sv__hint">← → 切换 · 可全屏</span>
        <button class="sv__fs" type="button" @click="toggleFullscreen">
          <AppIcon :name="isFull ? 'close' : 'expand'" :size="15" />
          <span>{{ isFull ? '退出全屏' : '全屏' }}</span>
        </button>
      </div>
    </div>

    <aside class="sv__rail" aria-label="幻灯片缩略图">
      <button
        v-for="(thumb, i) in thumbs"
        :key="thumb"
        ref="thumbEls"
        type="button"
        class="sv__thumb"
        :class="{ 'is-active': i === index }"
        :aria-label="`第 ${i + 1} 页`"
        :aria-current="i === index ? 'true' : undefined"
        @click="go(i)"
      >
        <img :src="asset(thumb)" alt="" loading="lazy" />
        <span>{{ pad(i + 1) }}</span>
      </button>
    </aside>
  </div>
</template>

<style scoped>
.sv {
  display: grid;
  grid-template-columns: minmax(0, 1fr) 178px;
  height: calc(100vh - 64px);
  background: #0b0907;
  overflow: hidden;
}

.sv__stage {
  position: relative;
  display: flex;
  align-items: center;
  justify-content: center;
  min-width: 0;
  min-height: 0;
  padding: 26px 76px;
  touch-action: pan-y;
  isolation: isolate;
}

.sv__bg {
  position: absolute;
  inset: -48px;
  z-index: 0;
  background-size: cover;
  background-position: center;
  filter: blur(46px) saturate(0.9);
  opacity: 0.26;
  transform: scale(1.08);
  pointer-events: none;
  transition: background-image 0.4s ease;
}

.sv__stage:fullscreen {
  padding: 26px;
  background: #060504;
}

.sv__img {
  position: relative;
  z-index: 1;
  max-width: 100%;
  max-height: calc(100vh - 64px - 72px);
  width: auto;
  height: auto;
  object-fit: contain;
  border-radius: 3px;
  box-shadow: 0 40px 90px -40px rgba(0, 0, 0, 0.9);
  background: #fff;
  user-select: none;
}

.sv__stage:fullscreen .sv__img {
  max-height: calc(100vh - 52px);
}

.sv__nav {
  position: absolute;
  top: 50%;
  z-index: 4;
  display: grid;
  place-items: center;
  width: 46px;
  height: 46px;
  border-radius: 50%;
  border: 1px solid rgba(255, 255, 255, 0.16);
  color: rgba(255, 253, 248, 0.86);
  background: rgba(20, 17, 12, 0.55);
  backdrop-filter: blur(8px);
  transform: translateY(-50%);
  transition: background 0.2s ease, border-color 0.2s ease, opacity 0.2s ease;
}

.sv__nav:hover:not(:disabled) {
  background: rgba(176, 124, 47, 0.85);
  border-color: rgba(255, 255, 255, 0.5);
}

.sv__nav:disabled {
  opacity: 0.25;
  cursor: default;
}

.sv__nav--prev {
  left: 18px;
}

.sv__nav--next {
  right: 18px;
}

.sv__hud {
  position: absolute;
  left: 24px;
  right: 24px;
  bottom: 16px;
  display: flex;
  align-items: center;
  gap: 16px;
  pointer-events: none;
}

.sv__hud > * {
  pointer-events: auto;
}

.sv__counter {
  display: inline-flex;
  align-items: baseline;
  gap: 3px;
  padding: 7px 12px;
  border-radius: 999px;
  background: rgba(12, 10, 7, 0.62);
  border: 1px solid rgba(255, 255, 255, 0.12);
  font-family: var(--mono);
  font-size: 11px;
  color: rgba(255, 253, 248, 0.55);
  backdrop-filter: blur(8px);
}

.sv__counter b {
  font-size: 15px;
  color: var(--gold-soft);
  font-weight: 600;
}

.sv__hint {
  font-family: var(--mono);
  font-size: 10px;
  letter-spacing: 0.1em;
  color: rgba(255, 253, 248, 0.32);
}

.sv__fs {
  display: inline-flex;
  align-items: center;
  gap: 7px;
  margin-left: auto;
  height: 34px;
  padding: 0 14px;
  border-radius: 999px;
  border: 1px solid rgba(255, 255, 255, 0.14);
  background: rgba(12, 10, 7, 0.62);
  color: rgba(255, 253, 248, 0.7);
  font-size: 11px;
  backdrop-filter: blur(8px);
  transition: color 0.2s ease, border-color 0.2s ease;
}

.sv__fs:hover {
  color: #fff;
  border-color: var(--gold);
}

.sv__rail {
  display: flex;
  flex-direction: column;
  gap: 9px;
  padding: 16px 12px 20px;
  overflow-y: auto;
  overscroll-behavior: contain;
  border-left: 1px solid rgba(255, 255, 255, 0.07);
  background: #100d09;
  scrollbar-width: thin;
  scrollbar-color: rgba(255, 255, 255, 0.16) transparent;
}

.sv__thumb {
  position: relative;
  flex: 0 0 auto;
  border-radius: 6px;
  overflow: hidden;
  border: 1.5px solid transparent;
  opacity: 0.55;
  transition: opacity 0.2s ease, border-color 0.2s ease, transform 0.2s ease;
}

.sv__thumb img {
  width: 100%;
  aspect-ratio: 16 / 9;
  object-fit: cover;
  background: #fff;
}

.sv__thumb span {
  position: absolute;
  right: 5px;
  bottom: 4px;
  padding: 0 4px;
  border-radius: 3px;
  background: rgba(0, 0, 0, 0.55);
  font-family: var(--mono);
  font-size: 9px;
  color: rgba(255, 255, 255, 0.75);
}

.sv__thumb:hover {
  opacity: 0.85;
}

.sv__thumb.is-active {
  opacity: 1;
  border-color: var(--gold);
  transform: translateX(-2px);
}

.fade-enter-active,
.fade-leave-active {
  transition: opacity 0.24s ease;
}

.fade-enter-from,
.fade-leave-to {
  opacity: 0;
}

@media (max-width: 860px) {
  .sv {
    grid-template-columns: 1fr;
    grid-template-rows: minmax(0, 1fr) 88px;
    height: calc(100vh - 56px);
  }

  .sv__stage {
    padding: 12px 8px 40px;
  }

  .sv__img {
    max-height: calc(100vh - 56px - 88px - 52px);
  }

  .sv__nav {
    width: 38px;
    height: 38px;
  }

  .sv__nav--prev {
    left: 8px;
  }

  .sv__nav--next {
    right: 8px;
  }

  .sv__hud {
    left: 10px;
    right: 10px;
    bottom: 8px;
    gap: 8px;
  }

  .sv__hint {
    display: none;
  }

  .sv__rail {
    flex-direction: row;
    gap: 8px;
    padding: 8px 10px;
    overflow-x: auto;
    overflow-y: hidden;
    border-left: 0;
    border-top: 1px solid rgba(255, 255, 255, 0.07);
  }

  .sv__thumb {
    flex: 0 0 104px;
  }

  .sv__thumb.is-active {
    transform: translateY(-2px);
  }
}
</style>
