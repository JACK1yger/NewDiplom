<template>
  <div>
    <h2>Вход</h2>
    <input v-model="username" placeholder="Логин" />
    <input v-model="password" type="password" placeholder="Пароль" />
    <button @click="login">Войти</button>
  </div>
</template>

<script>
import axios from 'axios'

export default {
  data() {
    return {
      username: '',
      password: ''
    }
  },
  methods: {
    async login() {
      try {
        const res = await axios.post('http://127.0.0.1:8000/api/token/', {
          username: this.username,
          password: this.password
        })

        localStorage.setItem('token', res.data.access)

        window.location.reload()

        alert('Успешный вход')
      } catch (e) {
        alert('Ошибка')
      }
    }
  }
}
</script>