<script setup>
import { computed } from 'vue'
import { useRoute } from 'vue-router'
import SiteNav from './components/SiteNav.vue'
import SiteFooter from './components/SiteFooter.vue'

const route = useRoute()
const immersive = computed(() => route.name === 'preview')
</script>

<template>
  <SiteNav v-if="!immersive" />
  <RouterView v-slot="{ Component }">
    <Transition name="page" mode="out-in">
      <component :is="Component" :key="route.path" />
    </Transition>
  </RouterView>
  <SiteFooter v-if="!immersive" />
</template>
