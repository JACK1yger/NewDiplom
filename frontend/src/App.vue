<script>
import Login from './Login.vue'
import Content from './Content.vue'
import Landing from './Landing.vue'
import Pages from './Pages.vue'
import axios from 'axios'

export default {

  components: {
    Login,
    Content,
    Landing,
    Pages
  },

  data() {
    return {
      isAuth: false,
      loading: true,
      role: '',

      // UI
      showLogin: false,
      showPages: false
    }
  },

  async mounted() {

    const token = localStorage.getItem('token')

    // НЕ АВТОРИЗОВАН
    if (!token) {
      this.loading = false
      return
    }

    try {

      // ПРОВЕРКА ТОКЕНА
      const res = await axios.get(
        'http://127.0.0.1:8000/api/me/',
        {
          headers: {
            Authorization: `Bearer ${token}`
          }
        }
      )

      this.role = res.data.role
      this.isAuth = true

    } catch (e) {

      localStorage.removeItem('token')
      this.isAuth = false

    }

    this.loading = false
  }
}
</script>

<template>

  <div class="app">

    <!-- LOADING -->
    <div
      v-if="loading"
      class="loading"
    >
      Загрузка...
    </div>

    <!-- LANDING -->
    <Landing
      v-else-if="!isAuth && !showLogin && !showPages"
      @open-login="showLogin = true"
      @open-pages="showPages = true"
    />

    <!-- LOGIN -->
    <Login
      v-else-if="!isAuth && showLogin"
      @back="showLogin = false"
    />

    <!-- PAGES -->
    <Pages
      v-else-if="!isAuth && showPages"
      @back="showPages = false"
      @go-home="showPages = false"
    />

    <!-- ADMIN -->
    <Content v-else />

  </div>

</template>

<style>
* {
  box-sizing: border-box;
}

body {
  margin: 0;
  background: #f4f7fb;
  font-family: Inter, Arial, sans-serif;
  color: #111827;
}

.app {
  min-height: 100vh;
}

/* LOADING */

.loading {
  display: flex;
  align-items: center;
  justify-content: center;
  height: 100vh;
  font-size: 24px;
  font-weight: bold;
}

/* QUILL */

.ql-toolbar {
  border-radius: 12px 12px 0 0;
  background: white;
  border: 1px solid #ddd;
}

.ql-container {
  border-radius: 0 0 12px 12px;
  border: 1px solid #ddd;
  background: white;
  min-height: 250px;
}

.ql-editor {
  font-size: 16px;
  line-height: 1.7;
}

/* TYPOGRAPHY */

.content-view h1 {
  font-size: 42px;
  margin-bottom: 20px;
}

.content-view h2 {
  font-size: 32px;
  margin-bottom: 16px;
}

.content-view h3 {
  font-size: 24px;
  margin-bottom: 12px;
}

.content-view p {
  margin-bottom: 14px;
}

.content-view img {
  max-width: 100%;
  border-radius: 12px;
  margin: 20px 0;
}

.content-view blockquote {
  border-left: 4px solid #4f46e5;
  padding-left: 15px;
  color: #555;
  margin: 20px 0;
}

.content-view pre {
  background: #111827;
  color: white;
  padding: 15px;
  border-radius: 10px;
  overflow-x: auto;
}

/* BUTTONS */

button {
  transition: 0.2s;
}

button:hover {
  opacity: 0.9;
  transform: translateY(-1px);
}
.container {
  max-width: 900px;
  margin: auto;
  font-family: Arial;
}

.editor-block {
  margin-bottom: 30px;
}

.preview {
  border: 1px solid #ddd;
  padding: 15px;
  border-radius: 10px;
  background: #fafafa;
}

.content-list {
  margin-top: 20px;
}

.card {
  border: 1px solid #ddd;
  padding: 20px;
  border-radius: 12px;
  margin-bottom: 20px;
  background: white;
}

.actions {
  margin-top: 10px;
}

.content-view img {
  max-width: 100%;
  border-radius: 8px;
}
.ql-toolbar {
  border-radius: 10px 10px 0 0;
  background: #f5f5f5;
}

.ql-container {
  border-radius: 0 0 10px 10px;
  min-height: 200px;
  font-size: 16px;
}

.ql-editor {
  padding: 15px;
}

.ql-editor img {
  max-width: 100%;
  border-radius: 8px;
  margin: 10px 0;
}
.content-list {
  display: flex;
  flex-direction: column;
  gap: 15px;
}

.card {
  border: 1px solid #ddd;
  padding: 15px;
  border-radius: 12px;
  background: white;
  box-shadow: 0 2px 5px rgba(0,0,0,0.05);
}

.card h3 {
  margin-bottom: 10px;
}

.date {
  color: gray;
  font-size: 12px;
  margin-top: 10px;
}

.actions {
  margin-top: 10px;
}
.builder-bar {
  display: flex;
  gap: 8px;
  margin-bottom: 10px;
}

/* Блоки страницы */
.hero-block {
  background: linear-gradient(135deg, #4f46e5, #9333ea);
  color: white;
  padding: 40px;
  border-radius: 12px;
  text-align: center;
  margin: 15px 0;
}

.hero-block h1 {
  margin-bottom: 10px;
}

/* Разделитель */
.ql-editor hr {
  border: none;
  border-top: 2px solid #ddd;
  margin: 20px 0;
}

/* Улучшим типографику */
.ql-editor h1, .ql-editor h2, .ql-editor h3 {
  margin: 12px 0;
}

.ql-editor p {
  line-height: 1.6;
}
.content-view {
  font-size: 16px;
  line-height: 1.6;
}

/* Заголовки */
.content-view h1 {
  font-size: 28px;
  margin: 10px 0;
}

.content-view h2 {
  font-size: 24px;
  margin: 10px 0;
}

.content-view h3 {
  font-size: 20px;
  margin: 10px 0;
}

/* Текст */
.content-view p {
  margin: 8px 0;
}

/* Списки */
.content-view ul {
  padding-left: 20px;
}

.content-view li {
  margin: 5px 0;
}

/* Картинки */
.content-view img {
  max-width: 100%;
  border-radius: 8px;
  margin: 10px 0;
}

/* Цитаты */
.content-view blockquote {
  border-left: 4px solid #ccc;
  padding-left: 10px;
  color: #555;
  margin: 10px 0;
}

/* Код */
.content-view pre {
  background: #f4f4f4;
  padding: 10px;
  border-radius: 6px;
}
/* 🔥 Quill размеры текста */
.ql-size-small {
  font-size: 12px;
}

.ql-size-large {
  font-size: 20px;
}

.ql-size-huge {
  font-size: 28px;
}

/* 🔥 Выравнивание */
.ql-align-center {
  text-align: center;
}

.ql-align-right {
  text-align: right;
}

.ql-align-justify {
  text-align: justify;
}

/* 🔥 Жирный и курсив (иногда не применяется) */
.ql-editor strong {
  font-weight: bold;
}

.ql-editor em {
  font-style: italic;
}

/* 🔥 Списки */
.ql-editor ul {
  list-style: disc;
  padding-left: 20px;
}

.ql-editor ol {
  list-style: decimal;
  padding-left: 20px;
}
/* Sans-serif (по умолчанию) */
.ql-font-sans-serif {
  font-family: Arial, Helvetica, sans-serif;
}

/* Serif */
.ql-font-serif {
  font-family: "Times New Roman", Times, serif;
}

/* Monospace */
.ql-font-monospace {
  font-family: "Courier New", monospace;
}
.ql-editor .ql-font-serif {
  font-family: "Times New Roman", Times, serif;
}

.ql-editor .ql-font-monospace {
  font-family: "Courier New", monospace;
}
.ql-editor h1 {
  font-size: 28px;
  font-weight: bold;
}

.ql-editor h2 {
  font-size: 24px;
  font-weight: bold;
}

.ql-editor h3 {
  font-size: 20px;
  font-weight: bold;
}
</style>