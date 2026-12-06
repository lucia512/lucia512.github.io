import { createRouter, createWebHashHistory } from 'vue-router'
import HomeView from './views/HomeView.vue'
import ResearchView from './views/ResearchView.vue'
import ReportsView from './views/ReportsView.vue'
import TeacherView from './views/TeacherView.vue'
import PreviewView from './views/PreviewView.vue'
import { findTeacher, findResource } from './data/site'

const router = createRouter({
  history: createWebHashHistory(),
  routes: [
    { path: '/', name: 'home', component: HomeView },
    { path: '/research', name: 'research', component: ResearchView },
    { path: '/reports', name: 'reports', component: ReportsView },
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
  let title = '明辨 · 中小学信息科技教学中生成式AI伦理素养培育实践研究'
  if (to.name === 'research') {
    title = '研究概况 · 生成式AI伦理素养培育实践研究'
  } else if (to.name === 'reports') {
    title = '调研报告 · 生成式AI伦理素养培育实践研究'
  } else if (to.name === 'teacher') {
    const teacher = findTeacher(to.params.slug)
    if (teacher) title = `${teacher.name} · ${teacher.caseLabel} · 明辨`
  } else if (to.name === 'preview') {
    const resource = findResource(to.params.id)
    if (resource) title = `${resource.title} · 在线预览 · 明辨`
  }
  document.title = title
})

export default router
