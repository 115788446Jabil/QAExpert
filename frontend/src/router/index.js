import { createRouter, createWebHistory } from 'vue-router'
import HomePage from '../views/HomePage.vue'
import SearchPage from '../views/SearchPage.vue'
import CasesPage from '../views/CasesPage.vue'

const routes = [
  {
    path: '/',
    name: 'Home',
    component: HomePage
  },
  {
    path: '/search',
    name: 'Search',
    component: SearchPage
  },
  {
    path: '/cases',
    name: 'Cases',
    component: CasesPage
  }
]

const router = createRouter({
  history: createWebHistory(),
  routes
})

export default router