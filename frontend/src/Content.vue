<template>
  <div>
    <h2>Контент</h2>

    <p>Роль: {{ role }}</p>

    <button @click="logout">Выйти</button>

    <!-- СОЗДАНИЕ -->
    <div v-if="canCreate">
      <input v-model="newTitle" placeholder="Заголовок" />

      <QuillEditor
        ref="editor"
        :key="editorKey"
        v-model:content="newBody"
        contentType="html"
        :toolbar="toolbarOptions"
        style="height: 200px; margin-bottom: 10px;"
        />

      <button @click="createContent">Создать</button>
      <button style="margin-left:10px;" @click="clearForm">Очистить</button>
      <div class="builder-bar">
        <button @click="insertHero">Hero</button>
        <button @click="insertHeading">Заголовок</button>
        <button @click="insertText">Текст</button>
        <button @click="insertImagePrompt">Картинка</button>
        <button @click="insertDivider">Разделитель</button>
      </div>

      <h4>Предпросмотр:</h4>
      <div v-html="newBody" class="preview"></div>
    </div>

    <hr />

    <!-- СПИСОК -->
    <div class="content-list">
        <div class="card" v-for="item in content" :key="item.id">

            <h3>{{ item.title }}</h3>

            <div v-html="item.body" class="ql-editor"></div>

            <p class="date">
            {{ new Date(item.created_at).toLocaleString() }}
            </p>

            <!-- РЕДАКТИРОВАНИЕ -->
            <div v-if="editingId === item.id">
            <input v-model="editTitle" />

            <QuillEditor
                v-model:content="editBody"
                contentType="html"
                :toolbar="toolbarOptions"
                style="height: 200px; margin-bottom: 10px;"
            />

            <button @click="updateContent(item.id)">Сохранить</button>
            <button @click="editingId = null">Отмена</button>
            </div>

            <!-- КНОПКИ -->
            <div v-else class="actions">
            <button v-if="canEdit" @click="startEdit(item)">Редактировать</button>
            <button v-if="canDelete" @click="deleteContent(item.id)">Удалить</button>
            </div>

        </div>
    </div>
  </div>
</template>

<style>
.preview {
  border: 1px solid #ddd;
  padding: 10px;
  margin-top: 10px;
  border-radius: 8px;
  background: #fafafa;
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