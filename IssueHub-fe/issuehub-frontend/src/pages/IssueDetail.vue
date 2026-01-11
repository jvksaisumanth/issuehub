<script setup>
import { ref, onMounted } from 'vue'
import { useRoute } from 'vue-router'
import api from '@/api/client'

const route = useRoute()
const issueId = route.params.id

const issue = ref(null)
const comments = ref([])
const members = ref([])

const loading = ref(false)
const error = ref('')
const updating = ref(false)

const newComment = ref('')


const fetchIssue = async () => {
  loading.value = true
  error.value = ''

  try {
    const res = await api.get(`/issues/${issueId}/`)
    issue.value = res.data
  } catch {
    error.value = 'Failed to load issue'
  } finally {
    loading.value = false
  }
}


const fetchComments = async () => {
  try {
    const res = await api.get(`/issues/${issueId}/comments/`)
    comments.value = res.data
  } catch {}
}


const fetchMembers = async () => {
  try {
    const res = await api.get(`/projects/${issue.value.project}/members/`)
    members.value = res.data
  } catch {
    members.value = []
  }
}


const addComment = async () => {
  if (!newComment.value.trim()) return

  try {
    const res = await api.post(`/issues/${issueId}/comments/`, {
      body: newComment.value,
    })
    comments.value.push(res.data)
    newComment.value = ''
  } catch {
    alert('Failed to add comment')
  }
}


const updateIssue = async (payload) => {
  updating.value = true
  try {
    const res = await api.patch(`/issues/${issueId}/`, payload)
    issue.value = res.data
  } catch {
    alert('Failed to update issue')
  } finally {
    updating.value = false
  }
}

onMounted(async () => {
  await fetchIssue()
  await fetchComments()
  await fetchMembers()
})
</script>

<template>
  <div style="padding: 24px; max-width: 900px; margin: auto;">
    <p v-if="loading">Loading issue…</p>
    <p v-if="error" style="color: red;">{{ error }}</p>

    <div v-if="issue">

      <h1 style="font-size: 26px; font-weight: 700;">
        {{ issue.title }}
      </h1>

      <p style="color: #6b7280; margin-top: 4px;">
        Issue #{{ issue.id }}
      </p>


      <div style="margin-top: 16px; display: flex; gap: 24px; flex-wrap: wrap;">
  
        <div>
          <label>Status</label>
          <select
            :value="issue.status"
            @change="updateIssue({ status: $event.target.value })"
            :disabled="updating"
            style="margin-left: 8px;"
          >
            <option value="open">Open</option>
            <option value="in_progress">In Progress</option>
            <option value="resolved">Resolved</option>
            <option value="closed">Closed</option>
          </select>
        </div>

        <div>
          <label>Priority</label>
          <select
            :value="issue.priority"
            @change="updateIssue({ priority: $event.target.value })"
            :disabled="updating"
            style="margin-left: 8px;"
          >
            <option value="low">Low</option>
            <option value="medium">Medium</option>
            <option value="high">High</option>
            <option value="critical">Critical</option>
          </select>
        </div>


        <div>
          <label>Assignee</label>
          <select
            :value="issue.assignee?.id || ''"
            @change="
              updateIssue({
                assignee_id: $event.target.value || null,
              })
            "
            :disabled="updating"
            style="margin-left: 8px;"
          >
            <option value="">Unassigned</option>
            <option
              v-for="member in members"
              :key="member.id"
              :value="member.id"
            >
              {{ member.name || member.email }}
            </option>
          </select>
        </div>
      </div>

      <div style="margin-top: 24px;">
        <h3>Description</h3>
        <p style="margin-top: 8px;">
          {{ issue.description || 'No description provided.' }}
        </p>
      </div>


      <div style="margin-top: 32px;">
        <h3>Comments</h3>

        <div
          v-for="comment in comments"
          :key="comment.id"
          style="
            margin-top: 12px;
            padding: 12px;
            border: 1px solid #e5e7eb;
            border-radius: 6px;
          "
        >
          <p style="font-size: 14px;">
            {{ comment.body }}
          </p>
          <p style="font-size: 12px; color: #6b7280; margin-top: 4px;">
            by {{ comment.author.name }}
          </p>
        </div>


        <div style="margin-top: 16px;">
          <textarea
            v-model="newComment"
            placeholder="Add a comment…"
            style="width: 100%; padding: 8px; margin-bottom: 8px;"
          />
          <button
            @click="addComment"
            style="
              background: #ff9966;
              color: white;
              padding: 6px 12px;
              border-radius: 4px;
            "
          >
            Add Comment
          </button>
        </div>
      </div>
    </div>
  </div>
</template>
