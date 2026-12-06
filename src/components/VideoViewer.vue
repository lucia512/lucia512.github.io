<script setup>
import { ref } from 'vue'
import { asset } from '../data/site'
import AppIcon from './AppIcon.vue'

const props = defineProps({
  src: { type: String, required: true },
  poster: { type: String, default: '' },
  title: { type: String, default: '' },
  external: { type: String, default: '' },
})

const playing = ref(false)
</script>

<template>
  <div class="video-view">
    <div class="video-view__stage">
      <div class="video-view__frame">
        <template v-if="!playing">
          <img v-if="poster" class="video-view__poster" :src="asset(poster)" :alt="title" />
          <span class="video-view__shade" aria-hidden="true"></span>
          <button
            type="button"
            class="video-view__play"
            aria-label="播放课堂实录（Bilibili，40 分 16 秒）"
            @click="playing = true"
          >
            <span class="video-view__play-icon">
              <AppIcon name="play" :size="24" />
            </span>
          </button>
        </template>
        <iframe
          v-else
          :src="src"
          :title="title"
          allow="autoplay; fullscreen; picture-in-picture"
          allowfullscreen
          referrerpolicy="no-referrer-when-downgrade"
        ></iframe>
      </div>
    </div>
    <div class="video-view__foot">
      <span>
        <AppIcon name="play" :size="12" />
        视频托管于 Bilibili · 40:16 · 支持清晰度切换与全屏
      </span>
      <a :href="external" target="_blank" rel="noopener">在 Bilibili 打开</a>
    </div>
  </div>
</template>

<style scoped>
.video-view {
  display: flex;
  flex-direction: column;
  height: calc(100vh - 64px);
  background:
    radial-gradient(circle at 50% 30%, rgba(47, 90, 75, 0.18), transparent 55%),
    #080b0a;
}

.video-view__stage {
  flex: 1;
  min-height: 0;
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 24px;
}

.video-view__frame {
  position: relative;
  width: min(1280px, 100%);
  aspect-ratio: 16 / 9;
  max-height: 100%;
  border-radius: 8px;
  overflow: hidden;
  background: #000;
  box-shadow: 0 40px 90px -40px rgba(0, 0, 0, 0.9);
}

.video-view__poster {
  width: 100%;
  height: 100%;
  object-fit: cover;
}

.video-view__shade {
  position: absolute;
  inset: 0;
  background:
    radial-gradient(circle at 50% 52%, rgba(8, 11, 10, 0.28), rgba(8, 11, 10, 0.62)),
    linear-gradient(180deg, rgba(8, 11, 10, 0.36), rgba(8, 11, 10, 0.56));
}

.video-view__play {
  position: absolute;
  left: 50%;
  top: 50%;
  transform: translate(-50%, -50%);
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 8px;
  padding: 16px;
  border-radius: 50%;
  color: #f7f2e8;
  text-align: center;
}

.video-view__play-icon {
  display: grid;
  place-items: center;
  width: 74px;
  height: 74px;
  padding-left: 5px;
  border-radius: 50%;
  border: 1px solid rgba(255, 255, 255, 0.6);
  background: rgba(12, 10, 7, 0.55);
  backdrop-filter: blur(8px);
  transition: background 0.25s ease, transform 0.25s ease, border-color 0.25s ease;
}

.video-view__play:hover .video-view__play-icon {
  background: var(--gold);
  border-color: var(--gold);
  color: var(--ink);
  transform: scale(1.06);
}

.video-view__frame iframe {
  display: block;
  width: 100%;
  height: 100%;
  border: 0;
  background: #000;
}

.video-view__foot {
  flex: 0 0 auto;
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 18px;
  padding: 10px 24px 14px;
  font-size: 10.5px;
  color: rgba(255, 253, 248, 0.4);
}

.video-view__foot span {
  display: inline-flex;
  align-items: center;
  gap: 6px;
}

.video-view__foot a {
  color: var(--gold-soft);
  border-bottom: 1px solid rgba(217, 174, 106, 0.4);
  padding-bottom: 2px;
  font-size: 11px;
  white-space: nowrap;
}

@media (max-width: 860px) {
  .video-view {
    height: calc(100vh - 56px);
  }

  .video-view__stage {
    padding: 10px;
  }

  .video-view__frame {
    border-radius: 4px;
  }

  .video-view__play-icon {
    width: 58px;
    height: 58px;
  }

  .video-view__foot {
    flex-direction: column;
    align-items: flex-start;
    gap: 6px;
    padding: 8px 12px 12px;
    font-size: 9.5px;
  }
}
</style>
