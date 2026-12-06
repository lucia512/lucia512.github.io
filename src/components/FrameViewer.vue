<script setup>
import { ref } from 'vue'
import { asset } from '../data/site'
import AppIcon from './AppIcon.vue'

const props = defineProps({
  src: { type: String, required: true },
  kind: { type: String, default: 'doc' },
  title: { type: String, default: '' },
})

const loaded = ref(false)
</script>

<template>
  <div class="frame" :class="`frame--${kind}`">
    <div v-if="!loaded" class="frame__loading">
      <span class="frame__spinner"></span>
      <span>{{ kind === 'app' ? '正在加载互动应用…' : '正在加载文档…' }}</span>
    </div>
    <iframe
      :src="asset(props.src)"
      :title="title"
      class="frame__body"
      @load="loaded = true"
    ></iframe>
    <span v-if="kind === 'app'" class="frame__tip">
      <AppIcon name="link" :size="12" />
      互动应用部分素材来自外部平台，首次打开需要联网
    </span>
    <span v-if="kind === 'doc'" class="frame__tip frame__tip--doc">
      复杂表格可左右滑动查看
    </span>
  </div>
</template>

<style scoped>
.frame {
  position: relative;
  height: calc(100vh - 64px);
  overflow: hidden;
}

.frame--doc {
  padding: 22px clamp(10px, 3vw, 44px);
  background:
    radial-gradient(circle at 50% 0%, rgba(255, 253, 248, 0.6), transparent 60%),
    #e8e0d0;
}

.frame--app {
  background: #f5f5f7;
}

.frame__body {
  width: 100%;
  height: 100%;
  border: 0;
  display: block;
  background: #fffdf8;
}

.frame--doc .frame__body {
  max-width: 1120px;
  margin: 0 auto;
  border-radius: 4px;
  box-shadow: 0 30px 70px -40px rgba(40, 30, 10, 0.55);
}

.frame__loading {
  position: absolute;
  inset: 0;
  z-index: 2;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  gap: 14px;
  background: rgba(240, 234, 222, 0.9);
  color: var(--muted);
  font-size: 12px;
  letter-spacing: 0.08em;
}

.frame__spinner {
  width: 26px;
  height: 26px;
  border-radius: 50%;
  border: 2px solid rgba(120, 95, 50, 0.18);
  border-top-color: var(--gold);
  animation: spin 0.8s linear infinite;
}

@keyframes spin {
  to {
    transform: rotate(360deg);
  }
}

.frame__tip {
  position: absolute;
  left: 50%;
  bottom: 16px;
  transform: translateX(-50%);
  display: inline-flex;
  align-items: center;
  gap: 6px;
  padding: 6px 12px;
  border-radius: 999px;
  background: rgba(20, 18, 14, 0.72);
  color: rgba(255, 253, 248, 0.8);
  font-size: 10.5px;
  white-space: nowrap;
  backdrop-filter: blur(6px);
  pointer-events: none;
}

.frame__tip--doc {
  display: none;
}

@media (max-width: 860px) {
  .frame {
    height: calc(100vh - 56px);
  }
  .frame--doc {
    padding: 8px;
  }
  .frame__tip {
    bottom: 10px;
    font-size: 9.5px;
    max-width: calc(100% - 20px);
    white-space: normal;
    text-align: center;
  }

  .frame__tip--doc {
    display: inline-flex;
  }
}
</style>
