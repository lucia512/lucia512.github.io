<script setup>
const props = defineProps({
  name: { type: String, default: 'arrow-up-right' },
  size: { type: [Number, String], default: 16 },
})

const paths = {
  'arrow-up-right': ['M7 17 17 7', 'M9 7h8v8'],
  'arrow-right': ['M4 12h15', 'M13 6l6 6-6 6'],
  'arrow-left': ['M20 12H5', 'M11 6l-6 6 6 6'],
  'chevron-left': ['M15 5l-7 7 7 7'],
  'chevron-right': ['M9 5l7 7-7 7'],
  'arrow-down': ['M12 4v16', 'M6 14l6 6 6-6'],
  doc: ['M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z', 'M14 3v5h5', 'M9 13h6', 'M9 17h4'],
  slides: ['M3 4h18v12H3z', 'M8 20h8', 'M12 16v4'],
  spark: ['M12 2.5l2.3 7.2L22 12l-7.7 2.3L12 21.5l-2.3-7.2L2 12l7.7-2.3z'],
  image: ['M4 4h16v16H4z', 'M4 16l4.5-4.5 3 3L16 10l4 4', 'M15.5 8.5h.01'],
  download: ['M12 3v12', 'M7 10l5 5 5-5', 'M4 21h16'],
  expand: ['M8 3H3v5', 'M16 3h5v5', 'M8 21H3v-5', 'M16 21h5v-5'],
  close: ['M6 6l12 12', 'M18 6L6 18'],
  link: ['M10.5 13.5a4.5 4.5 0 0 0 6.4 0l2.1-2.1a4.5 4.5 0 0 0-6.4-6.4L11.5 6', 'M13.5 10.5a4.5 4.5 0 0 0-6.4 0l-2.1 2.1a4.5 4.5 0 0 0 6.4 6.4l1.1-1.1'],
  play: ['M8 5l11 7-11 7z'],
  eye: ['M2 12s3.6-6 10-6 10 6 10 6-3.6 6-10 6S2 12 2 12z', 'M12 9.2a2.8 2.8 0 1 0 0 5.6 2.8 2.8 0 0 0 0-5.6z'],
  qr: ['M3 3h6v6H3z', 'M15 3h6v6h-6z', 'M3 15h6v6H3z', 'M15 15h3v3h-3z', 'M21 21h-3'],
  check: ['M4 12l5 5L20 6'],
}
</script>

<template>
  <svg
    class="icon"
    :width="size"
    :height="size"
    viewBox="0 0 24 24"
    fill="none"
    stroke="currentColor"
    stroke-width="1.7"
    stroke-linecap="round"
    stroke-linejoin="round"
    aria-hidden="true"
  >
    <path v-for="(d, i) in paths[props.name] || paths['arrow-up-right']" :key="i" :d="d" />
  </svg>
</template>

<style scoped>
.icon {
  flex: 0 0 auto;
}
</style>
