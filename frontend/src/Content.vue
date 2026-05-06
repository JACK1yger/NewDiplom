<template>
  <div class="container">

    <!-- HEADER -->
    <div class="topbar">

      <div>
        <h1>NeoCMS</h1>
        <p class="subtitle">
          Система управления цифровым контентом
        </p>
      </div>

      <div class="topbar-right">
        <span class="role-badge">
          {{ role }}
        </span>

        <button class="logout-btn" @click="logout">
          Выйти
        </button>
      </div>

    </div>

    <!-- СОЗДАНИЕ -->
    <div v-if="canCreate" class="editor-block">

      <div class="editor-header">

        <div>
          <h2>Создать страницу</h2>
          <p>
            Создание и публикация контента
          </p>
        </div>

        <div class="editor-actions-top">

          <button @click="insertHeroSection">
            Hero
          </button>

          <button @click="insertFeaturesSection">
            Карточки
          </button>

          <button @click="insertCTASection">
            CTA
          </button>

          <button @click="insertImagePrompt">
            Картинка
          </button>

        </div>

      </div>

      <input
        v-model="newTitle"
        placeholder="Заголовок страницы"
        class="page-title-input"
      />

      <!-- РЕДАКТОР -->
      <QuillEditor
        ref="editor"
        :key="editorKey"
        v-model:content="newBody"
        contentType="html"
        :toolbar="toolbarOptions"
        theme="snow"
        style="height: 350px; margin-bottom: 20px;"
      />

      <!-- КНОПКИ -->
      <div class="buttons">

        <button class="primary-btn" @click="createContent">
          Опубликовать
        </button>

        <button class="secondary-btn" @click="clearForm">
          Очистить
        </button>

      </div>

      <!-- ПРЕДПРОСМОТР -->
      <div class="preview-wrapper">

        <h3>Предпросмотр страницы</h3>

        <div v-html="newBody" class="preview content-view"></div>

      </div>

    </div>

    <!-- РАЗДЕЛИТЕЛЬ -->
    <div class="section-divider"></div>

    <!-- СПИСОК -->
    <div class="content-list">

      <div class="list-header">

        <div>
          <h2>Контент</h2>
          <p>
            Управление опубликованными страницами
          </p>
        </div>

      </div>

      <!-- КАРТОЧКИ -->
      <div
        class="card"
        v-for="item in content"
        :key="item.id"
      >

        <!-- ПРОСМОТР -->
        <div v-if="editingId !== item.id">

          <div class="card-header">

            <div>
              <h3>{{ item.title }}</h3>

              <p class="date">
                {{ new Date(item.created_at).toLocaleString() }}
              </p>
            </div>

            <div class="actions">

              <button
                v-if="canEdit"
                class="edit-btn"
                @click="startEdit(item)"
              >
                Редактировать
              </button>

              <button
                v-if="canDelete"
                class="delete-btn"
                @click="deleteContent(item.id)"
              >
                Удалить
              </button>

            </div>

          </div>

          <div
            v-html="item.body"
            class="content-view"
          ></div>

        </div>

        <!-- РЕДАКТИРОВАНИЕ -->
        <div v-else>

          <h3>Редактирование страницы</h3>

          <input
            v-model="editTitle"
            class="page-title-input"
          />

          <QuillEditor
            v-model:content="editBody"
            contentType="html"
            :toolbar="toolbarOptions"
            theme="snow"
            style="height: 350px; margin-bottom: 20px;"
          />

          <div class="buttons">

            <button
              class="primary-btn"
              @click="updateContent(item.id)"
            >
              Сохранить
            </button>

            <button
              class="secondary-btn"
              @click="editingId = null"
            >
              Отмена
            </button>

          </div>

        </div>

      </div>

    </div>

  </div>
</template>

<style>
/* ОСНОВА */

.container {
  max-width: 1400px;
  margin: auto;
  padding: 40px 20px;

  background:
    radial-gradient(circle at top left,
      rgba(99,102,241,0.08),
      transparent 30%
    ),
    #f8fafc;

  min-height: 100vh;
}

/* TOPBAR */

.topbar {
  display: flex;
  justify-content: space-between;
  align-items: center;

  margin-bottom: 40px;

  flex-wrap: wrap;

  gap: 20px;

  padding: 24px 28px;

  background: rgba(255,255,255,0.75);

  backdrop-filter: blur(12px);

  border: 1px solid rgba(255,255,255,0.6);

  border-radius: 24px;

  box-shadow:
    0 10px 30px rgba(0,0,0,0.06);
}

.topbar h1 {
  font-size: 36px;
  font-weight: 800;
  color: #111827;
}

.subtitle {
  color: #6b7280;
  margin-top: 5px;
}

.topbar-right {
  display: flex;
  align-items: center;
  gap: 15px;
}

.role-badge {
  padding: 8px 16px;

  border-radius: 999px;

  background:
    linear-gradient(
      135deg,
      #ede9fe,
      #ddd6fe
    );

  color: #6d28d9;

  font-weight: bold;
}

/* BUTTONS */

button {
  border: none;
  cursor: pointer;
  transition: 0.25s;
  font-weight: 600;
}

button:hover {
  transform: translateY(-2px);
}

.primary-btn {
  background:
    linear-gradient(
      135deg,
      #4f46e5,
      #7c3aed
    );

  color: white;

  padding: 14px 26px;

  border-radius: 14px;

  box-shadow:
    0 8px 20px rgba(79,70,229,0.25);
}

.secondary-btn {
  background: white;

  border: 1px solid #e5e7eb;

  padding: 14px 24px;

  border-radius: 14px;
}

.logout-btn {
  background:
    linear-gradient(
      135deg,
      #ef4444,
      #dc2626
    );

  color: white;

  padding: 12px 20px;

  border-radius: 12px;
}

/* EDITOR */

.editor-block {
  background: rgba(255,255,255,0.8);

  backdrop-filter: blur(12px);

  padding: 35px;

  border-radius: 28px;

  border: 1px solid rgba(255,255,255,0.7);

  box-shadow:
    0 10px 30px rgba(0,0,0,0.06);
}

.editor-header {
  display: flex;
  justify-content: space-between;
  align-items: center;

  margin-bottom: 25px;

  flex-wrap: wrap;

  gap: 20px;
}

.editor-header h2 {
  font-size: 30px;
  color: #111827;
}

.editor-header p {
  color: #6b7280;
}

.editor-actions-top {
  display: flex;
  gap: 10px;
  flex-wrap: wrap;
}

.editor-actions-top button {
  background: #111827;

  color: white;

  padding: 10px 18px;

  border-radius: 12px;

  font-size: 14px;
}

/* INPUT */

.page-title-input {
  width: 100%;

  padding: 18px;

  border: 1px solid #e5e7eb;

  border-radius: 16px;

  margin-bottom: 20px;

  font-size: 18px;

  outline: none;

  transition: 0.2s;

  background: white;
}

.page-title-input:focus {
  border-color: #6366f1;

  box-shadow:
    0 0 0 4px rgba(99,102,241,0.12);
}

/* PREVIEW */

.preview-wrapper {
  margin-top: 40px;
}

.preview-wrapper h3 {
  margin-bottom: 16px;
  color: #111827;
}

.preview {
  background: white;

  padding: 30px;

  border-radius: 22px;

  border: 1px solid #eee;

  box-shadow:
    0 8px 24px rgba(0,0,0,0.05);
}

/* CONTENT LIST */

.content-list {
  margin-top: 50px;
}

.list-header h2 {
  font-size: 34px;
}

.list-header p {
  color: #6b7280;
  margin-top: 6px;
}

/* CARDS */

.card {
  background:
    rgba(255,255,255,0.85);

  backdrop-filter: blur(10px);

  border: 1px solid rgba(255,255,255,0.7);

  border-radius: 28px;

  padding: 35px;

  margin-bottom: 30px;

  box-shadow:
    0 10px 30px rgba(0,0,0,0.06);
}

.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;

  margin-bottom: 25px;

  flex-wrap: wrap;

  gap: 20px;
}

.card-header h3 {
  font-size: 28px;
  color: #111827;
}

.date {
  color: #6b7280;
  font-size: 14px;
  margin-top: 5px;
}

.actions {
  display: flex;
  gap: 10px;
}

.edit-btn {
  background:
    linear-gradient(
      135deg,
      #4f46e5,
      #6366f1
    );

  color: white;

  padding: 10px 16px;

  border-radius: 12px;
}

.delete-btn {
  background:
    linear-gradient(
      135deg,
      #ef4444,
      #dc2626
    );

  color: white;

  padding: 10px 16px;

  border-radius: 12px;
}

/* HERO BLOCK */

.hero-section {
  padding: 90px 30px;

  text-align: center;

  background:
    linear-gradient(
      135deg,
      #4f46e5,
      #9333ea
    );

  color: white;

  border-radius: 28px;

  margin: 25px 0;

  box-shadow:
    0 10px 30px rgba(79,70,229,0.25);
}

/* FEATURES */

.features-grid {
  display: flex;
  gap: 20px;
  flex-wrap: wrap;

  margin: 30px 0;
}

.feature-card {
  flex: 1;
  min-width: 240px;

  background: white;

  padding: 30px;

  border-radius: 22px;

  border: 1px solid #eee;

  box-shadow:
    0 8px 20px rgba(0,0,0,0.05);

  transition: 0.25s;
}

.feature-card:hover {
  transform: translateY(-4px);
}

.feature-card h3 {
  margin-bottom: 14px;
}

/* CTA */

.cta-section {
  text-align: center;

  padding: 80px 20px;

  background:
    linear-gradient(
      135deg,
      #111827,
      #1f2937
    );

  color: white;

  border-radius: 28px;

  margin: 30px 0;
}

.cta-section button {
  margin-top: 20px;

  padding: 14px 30px;

  border-radius: 14px;

  background:
    linear-gradient(
      135deg,
      #4f46e5,
      #7c3aed
    );

  color: white;
}

/* QUILL */

.ql-toolbar {
  border-radius: 18px 18px 0 0;
  border: 1px solid #e5e7eb !important;
}

.ql-container {
  border-radius: 0 0 18px 18px;
  min-height: 250px;

  border: 1px solid #e5e7eb !important;

  background: white;
}

.ql-editor {
  font-size: 16px;
  line-height: 1.8;
}
</style>

<script>
import axios from 'axios'
import Quill from 'quill'

const Font = Quill.import('formats/font')

Font.whitelist = [
  'sans-serif',
  'serif',
  'monospace'
]

Quill.register(Font, true)

const BlockEmbed = Quill.import('blots/block/embed')

class DividerBlot extends BlockEmbed {
  static blotName = 'divider'
  static tagName = 'hr'
}

Quill.register(DividerBlot)

export default {
  data() {
    return {
      content: [],
      role: '',
      newTitle: '',
      newBody: '',
      editingId: null,
      editTitle: '',
      editBody: '',
      editorKey: 0,

      // 🔥 НОРМАЛЬНЫЙ TOOLBAR
      toolbarOptions: [
        [{ header: [1, 2, 3, false] }],
        [{ font: ['sans-serif', 'serif', 'monospace'] }],
        [{ size: ['small', false, 'large', 'huge'] }],

        ['bold', 'italic', 'underline', 'strike'],

        [{ color: [] }, { background: [] }],

        [{ list: 'ordered' }, { list: 'bullet' }],

        [{ align: [] }],

        ['blockquote', 'code-block'],

        ['link', 'image'],

        ['clean']
        ]
    }
  },

  computed: {
    canCreate() {
      return this.role === 'admin' || this.role === 'editor'
    },
    canEdit() {
      return this.role === 'admin' || this.role === 'editor'
    },
    canDelete() {
      return this.role === 'admin'
    }
  },

  methods: {
    insertHeroSection() {
      this.insertAtCursor(`
        <section class="hero-section">
          <h1>Современная CMS платформа</h1>
          <p>Управление цифровым контентом для бизнеса</p>
        </section>
      `)
    },
    insertFeaturesSection() {
      this.insertAtCursor(`
        <section class="features-grid">

          <div class="feature-card">
            <h3>Управление</h3>
            <p>Редактирование страниц и публикаций</p>
          </div>

          <div class="feature-card">
            <h3>Безопасность</h3>
            <p>Разграничение прав пользователей</p>
          </div>

          <div class="feature-card">
            <h3>Скорость</h3>
            <p>Быстрое обновление информации</p>
          </div>

        </section>
      `)
    },
    insertCTASection() {
      this.insertAtCursor(`
        <section class="cta-section">
          <h2>Начните использовать NeoCMS</h2>
          <button>Подробнее</button>
        </section>
      `)
    },
    getEditor() {
      return this.$refs.editor?.getQuill()
    },
    insertAtCursor(html) {

      const quill = this.getEditor()

      if (!quill) return

      const range = quill.getSelection(true)

      const index = range
        ? range.index
        : quill.getLength()

      quill.clipboard.dangerouslyPasteHTML(index, html)

      quill.setSelection(index + 1)
    },
    logout() {
      localStorage.removeItem('token')
      window.location.reload()
      
    },
    clearForm() {
        this.newTitle = ''
        this.newBody = ''
        this.editorKey++
    },
    getEditor() {
    return this.$refs.editor?.getQuill()
    },

    insertAtCursor(html) {
    const quill = this.getEditor()
    if (!quill) return
    const range = quill.getSelection(true)
    const index = range ? range.index : quill.getLength()
    quill.clipboard.dangerouslyPasteHTML(index, html)
    quill.setSelection(index + 1)
    },

    insertHero() {
    this.insertAtCursor(`
        <section class="hero-block">
        <h1>Заголовок страницы</h1>
        <p>Краткое описание или подзаголовок</p>
        </section>
    `)
    },

    insertHeading() {
    this.insertAtCursor(`<h2>Новый раздел</h2>`)
    },

    insertText() {
    this.insertAtCursor(`<p>Текстовый блок...</p>`)
    },

    insertImagePrompt() {
    const url = prompt('Вставь URL картинки')
    if (!url) return
    this.insertAtCursor(`<p><img src="${url}" /></p>`)
    },

    insertDivider() {
    const quill = this.getEditor()
    if (!quill) return
    quill.focus()
    const range = quill.getSelection(true)
    const index = range ? range.index : quill.getLength()
    quill.insertEmbed(index, 'divider', true)
    quill.setSelection(index + 1)
    },

    async loadData() {
      try {
        const token = localStorage.getItem('token')

        const res = await axios.get('http://127.0.0.1:8000/api/content/', {
          headers: { Authorization: `Bearer ${token}` }
        })
        this.content = res.data

        const me = await axios.get('http://127.0.0.1:8000/api/me/', {
          headers: { Authorization: `Bearer ${token}` }
        })
        this.role = me.data.role

      } catch (e) {
        console.error("Ошибка загрузки:", e)
        if (e.response?.data?.code === 'token_not_valid') {
          localStorage.removeItem('token')
          window.location.reload()
        }
      }
    },

    async createContent() {
    try {
        if (!this.newTitle || !this.newTitle.trim()) {
        alert("Введите заголовок")
        return
        }

        if (!this.newBody || this.newBody === '<p><br></p>') {
        alert("Введите текст")
        return
        }

        const token = localStorage.getItem('token')

        await axios.post('http://127.0.0.1:8000/api/content/', {
        title: this.newTitle.trim(),
        body: this.newBody
        }, {
        headers: { Authorization: `Bearer ${token}` }
        })

        this.clearForm()
        this.loadData()

    } catch (e) {
        console.error("Ошибка создания:", e.response?.data)
        alert(JSON.stringify(e.response?.data))
    }
    },

    startEdit(item) {
      this.editingId = item.id
      this.editTitle = item.title
      this.editBody = item.body
    },

    async updateContent(id) {
      try {
        const token = localStorage.getItem('token')

        await axios.patch(`http://127.0.0.1:8000/api/content/${id}/`, {
          title: this.editTitle,
          body: this.editBody
        }, {
          headers: { Authorization: `Bearer ${token}` }
        })

        this.editingId = null
        this.loadData()

      } catch (e) {
        console.error("Ошибка редактирования:", e.response?.data)

        if (e.response?.data?.code === 'token_not_valid') {
          localStorage.removeItem('token')
          window.location.reload()
        }

        alert("Ошибка редактирования")
      }
    },

    async deleteContent(id) {
      try {
        const token = localStorage.getItem('token')

        await axios.delete(`http://127.0.0.1:8000/api/content/${id}/`, {
          headers: { Authorization: `Bearer ${token}` }
        })

        this.loadData()

      } catch (e) {
        console.error("Ошибка удаления:", e.response?.data)

        if (e.response?.data?.code === 'token_not_valid') {
          localStorage.removeItem('token')
          window.location.reload()
        }

        alert("Ошибка удаления")
      }
    }
  },

  mounted() {
    this.loadData()
  }
}
</script>