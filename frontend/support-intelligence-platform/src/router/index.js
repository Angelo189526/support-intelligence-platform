import { createRouter, createWebHistory } from 'vue-router'
import Login from '../views/login.vue'
import AnalisisGeneral from '../views/AnalisisGeneral.vue'
import AnalisisDetallado from '../views/AnalisisDetallado.vue'

const routes = [
  { path: '/', name: 'Login', component: Login },
  { path: '/analisis-general', name: 'AnalisisGeneral', component: AnalisisGeneral },
  { path: '/analisis-detallado', name: 'AnalisisDetallado', component: AnalisisDetallado }
]

const router = createRouter({
  history: createWebHistory(),
  routes
})

export default router
