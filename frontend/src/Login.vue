<template>
  <div class="login-page">

    <div class="login-card">

      <!-- КНОПКА НАЗАД -->
      <button class="back-btn" @click="$emit('back')">
        ← Назад
      </button>

      <h2>Вход в CMS</h2>

      <p class="subtitle">
        Авторизация в системе управления контентом
      </p>

      <input
        v-model="username"
        placeholder="Логин"
      />

      <input
        v-model="password"
        type="password"
        placeholder="Пароль"
      />

      <button class="login-btn" @click="login">
        Войти
      </button>

    </div>

  </div>
</template>

<script>
import axios from 'axios'

export default {

  emits: ['back'],

  data() {
    return {
      username: '',
      password: ''
    }
  },

  methods: {

    async login() {
      try {

        const res = await axios.post(
          'http://127.0.0.1:8000/api/token/',
          {
            username: this.username,
            password: this.password
          }
        )

        localStorage.setItem('token', res.data.access)

        window.location.reload()

      } catch (e) {

        alert('Неверный логин или пароль')

      }
    }

  }
}
</script>

<style>
.login-page {
  min-height: 100vh;
  display: flex;
  align-items: center;
  justify-content: center;
  background:
    radial-gradient(circle at top left, #6366f1, transparent 40%),
    radial-gradient(circle at bottom right, #9333ea, transparent 40%),
    #0f172a;
  padding: 20px;
}

.login-card {
  width: 100%;
  max-width: 420px;
  background: rgba(255,255,255,0.08);
  backdrop-filter: blur(20px);
  border: 1px solid rgba(255,255,255,0.1);
  border-radius: 24px;
  padding: 40px;
  color: white;
  box-shadow: 0 10px 30px rgba(0,0,0,0.2);
}

.login-card h2 {
  margin-bottom: 10px;
  font-size: 34px;
}

.subtitle {
  color: #cbd5e1;
  margin-bottom: 30px;
}

.login-card input {
  width: 100%;
  padding: 16px;
  margin-bottom: 15px;
  border: none;
  border-radius: 12px;
  background: rgba(255,255,255,0.08);
  color: white;
  font-size: 16px;
}

.login-card input::placeholder {
  color: #cbd5e1;
}

.login-btn {
  width: 100%;
  padding: 16px;
  border: none;
  border-radius: 12px;
  background: white;
  color: #4f46e5;
  font-size: 16px;
  font-weight: bold;
  cursor: pointer;
  transition: 0.2s;
}

.login-btn:hover {
  transform: translateY(-2px);
}

.back-btn {
  margin-bottom: 25px;
  background: transparent;
  border: none;
  color: #cbd5e1;
  cursor: pointer;
  font-size: 15px;
}
</style>