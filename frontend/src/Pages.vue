<template>

  <div class="pages-container">

    <div class="topbar">

      <h1>
        Опубликованные страницы
      </h1>

      <a
        href="#"
        @click.prevent="$emit('back')"
        class="back-link"
        >
        ← На главную
        </a>

    </div>

    <!-- НЕТ КОНТЕНТА -->
    <div
      v-if="!pages.length"
      class="empty"
    >

      Нет опубликованного контента

    </div>

    <!-- СТРАНИЦЫ -->
    <div
      v-for="page in pages"
      :key="page.id"
      class="page-card"
    >

      <h2>
        {{ page.title }}
      </h2>

      <div
        v-html="page.body"
        class="content-view"
      ></div>

    </div>

  </div>

</template>

<script>
import axios from 'axios'

export default {

  data() {
    return {
      pages: []
    }
  },

  async mounted() {

    try {

      const res = await axios.get(
        'http://127.0.0.1:8000/api/content/'
      )

      this.pages = res.data

    } catch (e) {

      console.error(e)

    }

  }

}
</script>

<style>
.pages-container {
  max-width: 1200px;
  margin: auto;
  padding: 40px 20px;
}

.topbar {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 40px;
}

.page-card {
  background: white;
  border-radius: 24px;
  padding: 40px;
  margin-bottom: 30px;
  box-shadow: 0 8px 24px rgba(0,0,0,0.06);
}

.empty {
  text-align: center;
  padding: 80px;
  background: white;
  border-radius: 20px;
}
.back-link {
  color: #4f46e5;
  text-decoration: none;
  font-weight: bold;
}
</style>