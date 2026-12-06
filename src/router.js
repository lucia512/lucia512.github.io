import { createRouter, createWebHashHistory } from 'vue-router'
import HomeView from './views/HomeView.vue'
import TeacherView from './views/TeacherView.vue'
import PreviewView from './views/PreviewView.vue'
import { findTeacher, findResource } from './data/site'

const router = createRouter({
  history: createWebHashHistory(),
  routes: [
    { path: '/', name: 'home', component: HomeView },
    { path: '/teacher/:slug', name: 'teacher', component: TeacherView, props: true },
    { path: '/preview/:id', name: 'preview', component: PreviewView, props: true },
    { path: '/:pathMatch(.*)*', redirect: '/' },
  ],
  scrollBehavior(to, from, savedPosition) {
    if (savedPosition) return savedPosition
    if (to.hash) return { el: to.hash, top: 88, behavior: 'smooth' }
    return { top: 0 }
  },
})

router.afterEach((to) => {
  let title = '明辨 · AI 素养课堂'
  if (to.name === 'teacher') {
    const teacher = findTeacher(to.params.slug)
    if (teacher) title = `${teacher.name} · ${teacher.course.short} · 明辨`
  } else if (to.name === 'preview') {
    const resource = findResource(to.params.id)
    if (resource) title = `${resource.title} · 在线预览 · 明辨`
  }
  document.title = title
})

export default router
