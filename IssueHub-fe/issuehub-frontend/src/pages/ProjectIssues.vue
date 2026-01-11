<script setup>
import { ref, onMounted, watch } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import api from '@/api/client'

const route = useRoute()
const router = useRouter()

const projectId = route.params.id

const issues = ref([])
const members = ref([])

const loading = ref(false)
const error = ref('')

const showForm = ref(false)
const title = ref('')
const description = ref('')
const priority = ref('medium')
const assigneeId = ref(null)
const statusFilter = ref('')

const memberEmail = ref('')
const memberRole = ref('member')
const addingMember = ref(false)


const fetchIssues = async () => {
  loading.value = true
  error.value = ''

  try {
    const res = await api.get(`/projects/${projectId}/issues/`, {
      params: { status: statusFilter.value || undefined },
    })
    issues.value = res.data
  } catch {
    error.value = 'Failed to load issues'
  } finally {
    loading.value = false
  }
}

const fetchMembers = async () => {
  try {
    const res = await api.get(`/projects/${projectId}/members/`)
    members.value = res.data
  } catch {
    members.value = []
  }
}


const addMember = async () => {
  if (!memberEmail.value) return
  addingMember.value = true

  try {
    await api.post(`/projects/${projectId}/members/`, {
      email: memberEmail.value,
      role: memberRole.value,
    })
    memberEmail.value = ''
    memberRole.value = 'member'
    fetchMembers()
  } catch {
    alert('Failed to add member')
  } finally {
    addingMember.value = false
  }
}


const createIssue = async () => {
  if (!title.value.trim()) return

  try {
    const res = await api.post(`/projects/${projectId}/issues/`, {
      title: title.value,
      description: description.value,
      priority: priority.value,
      assignee_id: assigneeId.value || null,
    })

    issues.value.unshift(res.data)

    title.value = ''
    description.value = ''
    priority.value = 'medium'
    assigneeId.value = null
    showForm.value = false
  } catch {
    alert('Failed to create issue')
  }
}

const deleteIssue = async (issueId) => {
  if (!confirm('Are you sure you want to delete this issue?')) return

  try {
    await api.delete(`/issues/${issueId}/`)
    issues.value = issues.value.filter(i => i.id !== issueId)
  } catch {
    alert('You do not have permission to delete this issue')
  }
}


watch(statusFilter, fetchIssues)

onMounted(() => {
  fetchIssues()
  fetchMembers()
})
</script>

<template>
  <div style="padding: 24px; max-width: 1000px; margin: auto;">

    <div style="display: flex; justify-content: space-between; align-items: center;">
      <h1 style="font-size: 26px; font-weight: 700;">Project Issues</h1>

      <button
        @click="showForm = !showForm"
        style="background:#ff9966;color:white;padding:8px 14px;border-radius:6px;font-weight:600"
      >
        + New Issue
      </button>
    </div>

    <div
      style="margin-top:20px;padding:16px;background:#ff9966;border:1px solid #e5e7eb;border-radius:6px"
    >
      <h3 style="font-weight:600;margin-bottom:8px">Project Members</h3>

      <div
        v-for="m in members"
        :key="m.id"
        style="font-size:14px;margin-bottom:4px"
      >
        {{ m.name || m.email }} — <em>{{ m.role }}</em>
      </div>

 
      <div style="margin-top:10px;display:flex;gap:8px;flex-wrap:wrap">
        <input
          v-model="memberEmail"
          placeholder="User email"
          style="padding:6px;border:1px solid #ccc"
        />
        <select v-model="memberRole" style="padding:6px">
          <option value="member">Member</option>
          <option value="maintainer">Maintainer</option>
        </select>
        <button
          @click="addMember"
          :disabled="addingMember"
          style="background:#16a34a;color:white;padding:6px 12px;border-radius:4px"
        >
          Add
        </button>
      </div>
    </div>


    <div style="margin-top:16px">
      <label>Status:</label>
      <select v-model="statusFilter" style="margin-left:8px">
        <option value="">All</option>
        <option value="open">Open</option>
        <option value="in_progress">In Progress</option>
        <option value="resolved">Resolved</option>
        <option value="closed">Closed</option>
      </select>
    </div>

    <div
      v-if="showForm"
      style="margin-top:20px;background:#ff9966;padding:16px;border-radius:6px;border:1px solid #e5e7eb"
    >
      <input v-model="title" placeholder="Issue title" style="width:100%;margin-bottom:8px" />
      <textarea v-model="description" placeholder="Description" style="width:100%;margin-bottom:8px" />

      <select v-model="priority" style="margin-bottom:8px">
        <option value="low">Low</option>
        <option value="medium">Medium</option>
        <option value="high">High</option>
        <option value="critical">Critical</option>
      </select>

      <select v-model="assigneeId" style="margin-bottom:8px">
        <option :value="null">Unassigned</option>
        <option v-for="m in members" :key="m.id" :value="m.id">
          {{ m.name || m.email }}
        </option>
      </select>

      <div>
        <button @click="createIssue" style="background:#16a34a;color:white;padding:6px 12px">
          Create
        </button>
        <button @click="showForm=false" style="margin-left:6px">Cancel</button>
      </div>
    </div>


    <div v-if="issues.length" style="margin-top:24px">
      <div
        v-for="issue in issues"
        :key="issue.id"
        @click="router.push(`/issues/${issue.id}`)"
        style="cursor:pointer;padding:12px;border-bottom:1px solid #e5e7eb"
      >
        <strong>{{ issue.title }}</strong>
        <div style="font-size:12px">
          {{ issue.status }} | {{ issue.priority }} |
          Assignee:
          {{ issue.assignee ? issue.assignee.name || issue.assignee.email : 'Unassigned' }}
        </div>
        <button
      @click.stop="deleteIssue(issue.id)"
      style="
        margin-left: 12px;
        background: #dc2626;
        color: white;
        padding: 6px 10px;
        border-radius: 4px;
        font-size: 12px;
        cursor: pointer;
      "
    >
      Delete
    </button>
      </div>
    </div>

    <p v-else-if="!loading" style="margin-top:20px">No issues yet.</p>
  </div>
</template>
