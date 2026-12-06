<script setup>
import { computed, onMounted, onUnmounted, ref } from 'vue'
import { asset } from '../data/site'
import AppIcon from './AppIcon.vue'

const props = defineProps({
  images: { type: Array, required: true },
  title: { type: String, default: '' },
  desc: { type: String, default: '' },
})

const active = ref(0)
const lightbox = ref(false)
const current = computed(() => props.images[active.value] || props.images[0])

function select(index) {
  active.value = index
}

function openLightbox() {
  lightbox.value = true
}

function closeLightbox() {
  lightbox.value = false
}

function step(delta) {
  const total = props.images.length
  active.value = (active.value + delta + total) % total
}

function onKey(event) {
  if (!lightbox.value) return
  if (event.key === 'Escape') closeLightbox()
  if (event.key === 'ArrowRight') step(1)
  if (event.key === 'ArrowLeft') step(-1)
}

onMounted(() => window.addEventListener('keydown', onKey))
onUnmounted(() => window.removeEventListener('keydown', onKey))
</script>

<template>
  <div class="gal">
    <div class="gal__card">
      <span class="gal__badge">SCAN TO VIEW</span>
      <button class="gal__qr-btn" type="button" aria-label="放大二维码" @click="openLightbox">
        <img :src="asset(current.src)" class="gal__qr" :alt="current.label" />
      </button>
      <strong class="gal__label">{{ current.label }}</strong>
      <span class="gal__hint">微信「扫一扫」· 点击图片可放大</span>
    </div>

    <div class="gal__side">
      <p class="eyebrow">课堂记录 · 美篇</p>
      <h2>扫码回到<br />课堂现场</h2>
      <p class="gal__desc">{{ desc }}</p>

      <div class="gal__tabs" role="tablist" aria-label="选择二维码">
        <button
          v-for="(image, index) in images"
          :key="image.slug"
          type="button"
          role="tab"
          :aria-selected="index === active"
          class="gal__tab"
          :class="{ 'is-active': index === active }"
          @click="select(index)"
        >
          <span class="gal__tab-no">0{{ index + 1 }}</span>
          {{ image.label }}
        </button>
      </div>

      <button class="btn btn--sm gal__zoom" type="button" @click="openLightbox">
        放大二维码
        <AppIcon name="expand" :size="15" />
      </button>

      <span class="gal__foot">
        {{ title }} · 共 {{ images.length }} 张
      </span>
    </div>

    <Transition name="lb">
      <div v-if="lightbox" class="lightbox" @click.self="closeLightbox">
        <button class="lightbox__close" type="button" aria-label="关闭" @click="closeLightbox">
          <AppIcon name="close" :size="20" />
        </button>
        <button
          v-if="images.length > 1"
          class="lightbox__nav lightbox__nav--prev"
          type="button"
          aria-label="上一张"
          @click="step(-1)"
        >
          <AppIcon name="chevron-left" :size="24" />
        </button>
        <div class="lightbox__inner">
          <img :src="asset(current.src)" :alt="current.label" class="lightbox__img" />
          <div class="lightbox__cap">
            <strong>{{ current.label }}</strong>
            <span>{{ current.width }} × {{ current.height }} px</span>
          </div>
        </div>
        <button
          v-if="images.length > 1"
          class="lightbox__nav lightbox__nav--next"
          type="button"
          aria-label="下一张"
          @click="step(1)"
        >
          <AppIcon name="chevron-right" :size="24" />
        </button>
      </div>
    </Transition>
  </div>
</template>

<style scoped>
.gal {
  display: grid;
  grid-template-columns: minmax(0, 500px) minmax(0, 400px);
  gap: clamp(36px, 6vw, 94px);
  align-items: center;
  justify-content: center;
  min-height: calc(100vh - 64px);
  padding: 48px 40px;
  background:
    radial-gradient(circle at 24% 30%, rgba(255, 253, 248, 0.8), transparent 46%),
    radial-gradient(circle at 80% 76%, rgba(176, 124, 47, 0.12), transparent 50%),
    #efe7d7;
}

.gal__card {
  position: relative;
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 14px;
  padding: 42px 44px 32px;
  background: #fffdf8;
  border: 1px solid rgba(120, 95, 50, 0.18);
  border-radius: 10px;
  box-shadow: 0 40px 90px -60px rgba(40, 30, 10, 0.6);
}

.gal__card::before {
  content: "";
  position: absolute;
  inset: 10px;
  border: 1px solid rgba(120, 95, 50, 0.1);
  border-radius: 6px;
  pointer-events: none;
}

.gal__badge {
  font-family: var(--mono);
  font-size: 9px;
  letter-spacing: 0.26em;
  color: #a08a63;
}

.gal__qr-btn {
  padding: 14px;
  background: #fff;
  border: 1px solid #eee5d4;
  border-radius: 8px;
  transition: transform 0.25s ease, box-shadow 0.25s ease;
}

.gal__qr-btn:hover {
  transform: translateY(-2px);
  box-shadow: 0 18px 30px -22px rgba(40, 30, 10, 0.6);
}

.gal__qr {
  width: clamp(190px, 22vw, 300px);
  height: auto;
  image-rendering: pixelated;
}

.gal__label {
  font-family: var(--serif);
  font-size: 22px;
  color: #3f3118;
  letter-spacing: 0.04em;
}

.gal__hint {
  font-size: 11px;
  letter-spacing: 0.06em;
  color: #9b8a6a;
}

.gal__side h2 {
  font-family: var(--serif);
  font-size: clamp(34px, 3.8vw, 50px);
  line-height: 1.22;
  margin: 18px 0 20px;
  color: #2d261a;
  letter-spacing: -0.01em;
}

.gal__desc {
  font-size: 14px;
  line-height: 1.9;
  color: #746956;
  max-width: 360px;
}

.gal__tabs {
  display: flex;
  flex-direction: column;
  gap: 8px;
  margin: 28px 0 24px;
}

.gal__tab {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 11px 16px;
  border: 1px solid rgba(120, 95, 50, 0.2);
  border-radius: 8px;
  background: rgba(255, 253, 248, 0.5);
  color: #6d614c;
  font-size: 13px;
  text-align: left;
  transition: border-color 0.2s ease, background 0.2s ease, color 0.2s ease;
}

.gal__tab:hover {
  border-color: rgba(120, 95, 50, 0.45);
}

.gal__tab.is-active {
  background: #fffdf8;
  border-color: var(--gold);
  color: #2d261a;
  font-weight: 600;
}

.gal__tab-no {
  font-family: var(--mono);
  font-size: 10px;
  color: var(--gold);
}

.gal__zoom {
  background: #2b251b;
}

.gal__foot {
  display: block;
  margin-top: 18px;
  font-family: var(--mono);
  font-size: 10px;
  letter-spacing: 0.08em;
  color: #9b8a6a;
}

.lightbox {
  position: fixed;
  inset: 0;
  z-index: 200;
  display: grid;
  place-items: center;
  padding: 40px;
  background: rgba(10, 8, 5, 0.88);
  backdrop-filter: blur(8px);
}

.lightbox__inner {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 18px;
}

.lightbox__img {
  width: min(72vw, 520px);
  max-height: 76vh;
  object-fit: contain;
  padding: 16px;
  background: #fff;
  border-radius: 10px;
  image-rendering: pixelated;
}

.lightbox__cap {
  display: flex;
  align-items: center;
  gap: 14px;
  color: rgba(255, 253, 248, 0.85);
}

.lightbox__cap strong {
  font-family: var(--serif);
  font-size: 19px;
  font-weight: 600;
}

.lightbox__cap span {
  font-family: var(--mono);
  font-size: 10px;
  color: rgba(255, 253, 248, 0.4);
}

.lightbox__close {
  position: absolute;
  top: 22px;
  right: 26px;
  display: grid;
  place-items: center;
  width: 42px;
  height: 42px;
  border-radius: 50%;
  border: 1px solid rgba(255, 255, 255, 0.2);
  color: #fff;
}

.lightbox__nav {
  position: absolute;
  top: 50%;
  transform: translateY(-50%);
  display: grid;
  place-items: center;
  width: 46px;
  height: 46px;
  border-radius: 50%;
  border: 1px solid rgba(255, 255, 255, 0.18);
  color: #fff;
}

.lightbox__nav--prev {
  left: 28px;
}

.lightbox__nav--next {
  right: 28px;
}

.lb-enter-active,
.lb-leave-active {
  transition: opacity 0.25s ease;
}

.lb-enter-from,
.lb-leave-to {
  opacity: 0;
}

@media (max-width: 900px) {
  .gal {
    grid-template-columns: minmax(0, 1fr);
    gap: 36px;
    min-height: auto;
    padding: 34px 20px 60px;
  }

  .gal__card {
    max-width: 460px;
    width: 100%;
    margin: 0 auto;
    padding: 30px 24px 24px;
  }

  .gal__side {
    max-width: 460px;
    margin: 0 auto;
    width: 100%;
  }

  .gal__side h2 {
    font-size: 34px;
  }

  .gal__qr {
    width: min(64vw, 260px);
  }

  .lightbox {
    padding: 16px;
  }

  .lightbox__img {
    width: min(78vw, 380px);
    padding: 10px;
  }

  .lightbox__nav {
    width: 38px;
    height: 38px;
  }

  .lightbox__nav--prev {
    left: 6px;
  }

  .lightbox__nav--next {
    right: 6px;
  }

  .lightbox__close {
    top: 14px;
    right: 14px;
  }
}
</style>
