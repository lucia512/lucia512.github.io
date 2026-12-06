<script setup>
import { computed } from 'vue'
import { asset } from '../data/site'
import AppIcon from './AppIcon.vue'

const props = defineProps({
  resource: { type: Object, required: true },
  accent: { type: String, default: 'var(--gold)' },
  soft: { type: String, default: '#f1e7d3' },
})

const ghost = computed(() => (props.resource.title || '文').slice(0, 1))
</script>

<template>
  <RouterLink
    :to="`/preview/${resource.id}`"
    class="res-card"
    :style="{ '--card-accent': accent, '--card-soft': soft }"
    :aria-label="`${resource.title}，在线预览`"
  >
    <div class="res-cover">
      <span class="res-badge">{{ resource.badge }}</span>

      <img
        v-if="resource.kind === 'slides' || resource.kind === 'app'"
        class="res-cover__img"
        :src="asset(resource.cover)"
        :alt="`${resource.title} 预览`"
      />

      <template v-else-if="resource.kind === 'doc'">
        <div class="res-doc">
          <span class="res-doc__ghost" aria-hidden="true">{{ ghost }}</span>
          <span class="res-doc__kicker">TEACHING DOCUMENT</span>
          <strong class="res-doc__title">{{ resource.title }}</strong>
          <span class="res-doc__rule"></span>
          <span class="res-doc__hint">网页全文阅读 · 仅在线预览</span>
        </div>
      </template>

      <template v-else>
        <img class="res-qr__img" :src="asset(resource.cover)" alt="美篇二维码" />
        <span class="res-qr__hint">微信扫一扫 · 查看课堂记录</span>
      </template>
    </div>

    <div class="res-card__body">
      <h3 class="res-card__title">{{ resource.title }}</h3>
      <p class="res-card__desc">{{ resource.desc }}</p>
      <div class="res-card__foot">
        <span>{{ resource.meta }}</span>
        <span class="res-card__open">
          预览
          <AppIcon name="arrow-up-right" :size="14" />
        </span>
      </div>
    </div>
  </RouterLink>
</template>
