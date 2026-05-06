import { createRouter, createWebHistory } from 'vue-router'

import Landing from '../Landing.vue'
import Login from '../Login.vue'
import Content from '../Content.vue'
import Pages from '../Pages.vue'

const routes = [

  {
    path: '/',
    component: Landing
  },

  {
    path: '/login',
    component: Login
  },

  {
    path: '/pages',
    component: Pages
  },

  {
    path: '/admin',
    component: Content
  }

]

const router = createRouter({
  history: createWebHistory(),
  routes
})

export default router