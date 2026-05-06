<template>
  <div>

    <!-- NAVBAR -->
    <header class="navbar">

      <div class="logo">
        NeoCMS
      </div>

      <nav class="nav-links">

        <a
            href="#"
            @click.prevent="scrollToTop"
            >
            Главная
        </a>

        <a
          href="#"
          @click.prevent="$emit('open-pages')"
        >
          Страницы
        </a>

        <a href="#about">
          О системе
        </a>

        <a href="#contacts">
          Обратная связь
        </a>

      </nav>

      <button
        class="nav-login-btn"
        @click="$emit('open-login')"
      >
        Войти
      </button>

    </header>

    <!-- HERO -->
    <section class="hero">

      <div class="hero-content">

        <span class="badge">
          Современная CMS-платформа
        </span>

        <h1>
          Система управления цифровым контентом для бизнеса
        </h1>

        <p>
          Управляйте страницами, публикациями, новостями и цифровым контентом
          компании через удобную административную панель с разграничением прав доступа.
        </p>

        <div class="hero-buttons">

          <button
            class="catalog-btn"
            @click="$emit('open-pages')"
          >
            Просмотреть страницы
          </button>

          <button
            class="login-btn"
            @click="$emit('open-login')"
          >
            Войти в панель
          </button>

        </div>

      </div>

    </section>

    <!-- FEATURES -->
    <section class="features">

      <div class="feature-card">

        <div class="icon">📝</div>

        <h3>Управление контентом</h3>

        <p>
          Создание и редактирование страниц, публикаций и новостей
          через встроенный визуальный редактор.
        </p>

      </div>

      <div class="feature-card">

        <div class="icon">🔐</div>

        <h3>Разграничение прав</h3>

        <p>
          Поддержка ролей пользователей:
          администратор, редактор и пользователь системы.
        </p>

      </div>

      <div class="feature-card">

        <div class="icon">⚡</div>

        <h3>Быстрая публикация</h3>

        <p>
          Обновляйте информацию на сайте компании
          без привлечения разработчиков.
        </p>

      </div>

    </section>

    <!-- ABOUT -->
    <section class="about" id="about">

      <div class="about-content">

        <h2>
          Решение для малого и среднего бизнеса
        </h2>

        <p>
          Платформа предназначена для компаний, которым необходимо
          быстро управлять цифровым контентом, публиковать информацию,
          изменять содержимое сайта и распределять доступ между сотрудниками.
        </p>

      </div>

    </section>

    <!-- CONTACTS -->
    <section class="contacts" id="contacts">

      <h2>
        Обратная связь
      </h2>

      <p>
        Свяжитесь с нами для демонстрации системы
      </p>

      <div class="contacts-grid">

        <div class="contact-card">
          📧 support@neocms.kz
        </div>

        <div class="contact-card">
          ☎ +7 (777) 777-77-77
        </div>

        <div class="contact-card">
          📍 Караганда, Казахстан
        </div>

      </div>

    </section>

  </div>
</template>

<style>
.navbar {
  position: fixed;
  top: 0;
  left: 0;
  width: 100%;
  padding: 20px 50px;
  display: flex;
  justify-content: space-between;
  align-items: center;
  z-index: 1000;

  background: rgba(15, 23, 42, 0.75);
  backdrop-filter: blur(12px);

  border-bottom: 1px solid rgba(255,255,255,0.08);
}

.logo {
  font-size: 24px;
  font-weight: bold;
  color: white;
}

.nav-links {
  display: flex;
  gap: 30px;
}

.nav-links a {
  color: #d1d5db;
  text-decoration: none;
  transition: 0.2s;
}

.nav-links a:hover {
  color: white;
}

.nav-login-btn {
  background: white;
  color: #4f46e5;
  border: none;
  padding: 12px 20px;
  border-radius: 12px;
  cursor: pointer;
  font-weight: bold;
}
.pages {
  padding: 80px 20px;
  background: #f8fafc;
}

.page-card {
  max-width: 1100px;
  margin: auto;
  margin-bottom: 40px;
  background: white;
  padding: 40px;
  border-radius: 24px;
  box-shadow: 0 8px 24px rgba(0,0,0,0.06);
}
.contacts {
  padding: 100px 20px;
  background: #0f172a;
  color: white;
  text-align: center;
}

.contacts-grid {
  display: flex;
  justify-content: center;
  gap: 20px;
  margin-top: 40px;
  flex-wrap: wrap;
}

.contact-card {
  background: rgba(255,255,255,0.08);
  padding: 25px;
  border-radius: 18px;
  min-width: 240px;
}

.page-card h2 {
  font-size: 42px;
  margin-bottom: 25px;
}
.hero {
  padding-top: 140px;
  min-height: 100vh;
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 60px 20px;
  background:
    radial-gradient(circle at top left, #6366f1, transparent 40%),
    radial-gradient(circle at bottom right, #9333ea, transparent 40%),
    #0f172a;
  color: white;
}

.hero-content {
  max-width: 900px;
  text-align: center;
}

.badge {
  display: inline-block;
  padding: 10px 18px;
  border-radius: 999px;
  background: rgba(255,255,255,0.1);
  backdrop-filter: blur(10px);
  margin-bottom: 20px;
  font-size: 14px;
}

.hero h1 {
  font-size: 64px;
  line-height: 1.1;
  margin-bottom: 25px;
}

.hero p {
  font-size: 20px;
  line-height: 1.7;
  color: #d1d5db;
  max-width: 700px;
  margin: auto;
}

.hero-buttons {
  display: flex;
  justify-content: center;
  align-items: center;
  gap: 16px;
  margin-top: 40px;
  flex-wrap: wrap;
}

.catalog-btn,
.login-btn {
  width: auto;
  min-width: 190px;
}
.catalog-btn {
  padding: 16px 32px;
  border: none;
  border-radius: 12px;
  background: white;
  color: #4f46e5;
  font-weight: bold;
  cursor: pointer;
  font-size: 16px;
}

.login-btn {
  padding: 16px 32px;
  border: 1px solid rgba(255,255,255,0.2);
  border-radius: 12px;
  background: rgba(255,255,255,0.08);
  color: white;
  backdrop-filter: blur(10px);
  cursor: pointer;
  font-size: 16px;
}

/* FEATURES */

.features {
  display: flex;
  justify-content: center;
  gap: 25px;
  padding: 100px 20px;
  flex-wrap: wrap;
  background: #f8fafc;
}

.feature-card {
  width: 320px;
  background: white;
  border-radius: 20px;
  padding: 35px;
  box-shadow: 0 8px 24px rgba(0,0,0,0.05);
  transition: 0.3s;
}

.feature-card:hover {
  transform: translateY(-5px);
}

.feature-card .icon {
  font-size: 42px;
  margin-bottom: 20px;
}

.feature-card h3 {
  margin-bottom: 15px;
  font-size: 24px;
}

.feature-card p {
  color: #6b7280;
  line-height: 1.7;
}

/* ABOUT */

.about {
  padding: 100px 20px;
  background: white;
}

.about-content {
  max-width: 900px;
  margin: auto;
  text-align: center;
}

.about h2 {
  font-size: 42px;
  margin-bottom: 25px;
}

.about p {
  font-size: 18px;
  color: #6b7280;
  line-height: 1.8;
}

/* MOBILE */

@media (max-width: 768px) {

  .hero h1 {
    font-size: 42px;
  }

  .hero p {
    font-size: 18px;
  }

  .feature-card {
    width: 100%;
    max-width: 400px;
  }
}
</style>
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

  },
    methods: {

        scrollToTop() {

        window.scrollTo({
            top: 0,
            behavior: 'smooth'
        })

        }

    }

}
</script>