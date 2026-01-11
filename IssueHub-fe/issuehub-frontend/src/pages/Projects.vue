<script setup>
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import api from '@/api/client'

const router = useRouter()

const projects = ref([])
const loading = ref(false)
const error = ref('')

const showForm = ref(false)
const name = ref('')
const key = ref('')
const description = ref('')

const fetchProjects = async () => {
  loading.value = true
  try {
    const res = await api.get('/projects/')
    projects.value = res.data
  } catch (err) {
    error.value = 'Failed to load projects'
  } finally {
    loading.value = false
  }
}

const createProject = async () => {
  if (!name.value || !key.value) return

  try {
    const res = await api.post('/projects/', {
      name: name.value,
      key: key.value,
      description: description.value,
    })

    projects.value.push(res.data)
    showForm.value = false
    name.value = ''
    key.value = ''
    description.value = ''
  } catch {
    alert('Failed to create project')
  }
}

onMounted(fetchProjects)
</script>

<template>
  <div style="padding: 24px; max-width: 900px; margin: auto;">
    <div style="display: flex; justify-content: space-between; align-items: center;">
      <h1 style="font-size: 28px; font-weight: 700;">
        Projects
      </h1>

      <button
        @click="showForm = !showForm"
        style="
          background: #ff9966;
          color: white;
          padding: 8px 14px;
          border-radius: 6px;
          font-weight: 600;
        "
      >
        + New Project
      </button>
    </div>


    <div
      v-if="showForm"
      style="
        margin-top: 20px;
        background: #ff9966;
        padding: 16px;
        border-radius: 6px;
        border: 1px solid #e5e7eb;
      "
    >
      <input
        v-model="name"
        placeholder="Project name"
        style="width: 100%; padding: 8px; margin-bottom: 10px; border: 1px solid #ccc;"
      />
      <input
        v-model="key"
        placeholder="Project key (e.g. IH)"
        style="width: 100%; padding: 8px; margin-bottom: 10px; border: 1px solid #ccc;"
      />
      <textarea
        v-model="description"
        placeholder="Description"
        style="width: 100%; padding: 8px; margin-bottom: 10px; border: 1px solid #ccc;"
      />

      <button
        @click="createProject"
        style="
          background: #16a34a;
          color: white;
          padding: 8px 14px;
          border-radius: 6px;
          font-weight: 600;
        "
      >
        Create
      </button>
    </div>


    <p v-if="loading" style="margin-top: 20px;">Loading projects…</p>
    <p v-if="error" style="color: red; margin-top: 20px;">{{ error }}</p>


    <div
      v-if="projects.length"
      style="margin-top: 24px; display: grid; grid-template-columns: repeat(auto-fill, minmax(250px, 1fr)); gap: 16px;"
    >
      <div
        v-for="project in projects"
        :key="project.id"
        @click="router.push(`/projects/${project.id}`)"
        style="
          cursor: pointer;
          padding: 16px;
          background: white;
          border-radius: 8px;
          border: 1px solid #e5e7eb;
          box-shadow: 0 4px 10px rgba(0,0,0,0.05);
        "
      >
        <h2 style="font-size: 18px; font-weight: 700;">
          {{ project.name }}
        </h2>
        <p style="font-size: 14px; color: #6b7280;">
          {{ project.key }}
        </p>
        <p style="font-size: 14px; margin-top: 6px;">
          {{ project.description || 'No description' }}
        </p>
      </div>
    </div>

    <p v-else-if="!loading" style="margin-top: 20px;">
      No projects yet. Create one.
    </p>
  </div>
</template>
