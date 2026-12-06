import { createApp } from 'vue'
import App from './App.vue'
import router from './router'
import './styles/global.css'

const reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches

const reveal = {
  mounted(el, binding) {
    if (reduceMotion) return
    el.classList.add('reveal')
    if (binding.value?.delay) el.style.setProperty('--d', `${binding.value.delay}ms`)
    if (binding.value?.y) el.style.setProperty('--y', `${binding.value.y}px`)
    const observer = new IntersectionObserver(
      (entries) => {
        entries.forEach((entry) => {
          if (entry.isIntersecting) {
            el.classList.add('is-in')
            observer.disconnect()
          }
        })
      },
      { threshold: 0.12, rootMargin: '0px 0px -8% 0px' },
    )
    observer.observe(el)
  },
}

const app = createApp(App)
app.directive('reveal', reveal)
app.use(router)
app.mount('#app')
