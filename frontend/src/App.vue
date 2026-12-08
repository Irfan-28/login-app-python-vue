<script setup>
import { ref } from 'vue'

// FastAPI backend on port 8001 — see backend/main.py
const API_URL = 'http://localhost:8001/api/login'

const email = ref('')
const password = ref('')
const loading = ref(false)
const errorMessage = ref('')
const loggedInEmail = ref('')

async function onSubmit() {
  errorMessage.value = ''

  if (!email.value.trim() || !password.value) {
    errorMessage.value = 'Please enter both email and password.'
    return
  }

  loading.value = true
  try {
    const res = await fetch(API_URL, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        email: email.value.trim(),
        password: password.value,
      }),
    })

    const data = await res.json().catch(() => null)

    if (res.ok && data?.success) {
      loggedInEmail.value = data.email ?? email.value.trim()
      password.value = ''
    } else {
      errorMessage.value =
        data?.message ?? `Login failed (HTTP ${res.status}).`
    }
  } catch {
    errorMessage.value =
      'Could not reach the server. Is the backend running on port 8001?'
  } finally {
    loading.value = false
  }
}

function logout() {
  email.value = ''
  password.value = ''
  loggedInEmail.value = ''
  errorMessage.value = ''
}
</script>

<template>
  <div class="page">
    <div class="card">
      <!-- ================= LOGGED IN ================= -->
      <div
        v-if="loggedInEmail"
        class="success-card"
        role="status"
        aria-live="polite"
      >
        <div class="success-icon" aria-hidden="true">✓</div>
        <h1>Login Successful</h1>
        <p>Signed in as {{ loggedInEmail }}</p>
        <button type="button" class="btn btn-on-green" @click="logout">
          Sign out
        </button>
      </div>

      <!-- ================= LOGIN FORM ================= -->
      <template v-else>
        <div class="brand">
          <h1>Welcome back</h1>
          <p>Enter your credentials to sign in</p>
        </div>

        <form novalidate @submit.prevent="onSubmit">
          <div class="field">
            <label for="email">Email</label>
            <input
              id="email"
              v-model="email"
              type="email"
              name="email"
              placeholder="you@example.com"
              autocomplete="username"
              required
            />
          </div>

          <div class="field">
            <label for="password">Password</label>
            <input
              id="password"
              v-model="password"
              type="password"
              name="password"
              placeholder="Enter your password"
              autocomplete="current-password"
              required
            />
          </div>

          <div v-if="errorMessage" class="error" role="alert">
            {{ errorMessage }}
          </div>

          <button class="btn btn-primary" type="submit" :disabled="loading">
            {{ loading ? 'Signing in…' : 'Login' }}
          </button>
        </form>

        <p class="hint">
          Demo account: admin@example.com &nbsp;/&nbsp; admin@123
        </p>
      </template>
    </div>
  </div>
</template>

<style scoped>
/* ---------- page shell ---------- */
.page {
  min-height: 100vh;
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 24px;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
}

.card {
  width: 100%;
  max-width: 400px;
  background: #ffffff;
  border-radius: 18px;
  padding: 34px 30px;
  box-shadow: 0 24px 50px rgba(15, 23, 42, 0.28);
}

/* ---------- heading ---------- */
.brand h1 {
  margin: 0 0 6px;
  font-size: 25px;
  font-weight: 700;
  color: #0f172a;
}

.brand p {
  margin: 0 0 26px;
  font-size: 14px;
  color: #64748b;
}

/* ---------- fields ---------- */
.field {
  margin-bottom: 18px;
}

.field label {
  display: block;
  margin-bottom: 7px;
  font-size: 13px;
  font-weight: 600;
  color: #334155;
}

.field input {
  width: 100%;
  padding: 12px 14px;
  border: 1px solid #cbd5e1;
  border-radius: 10px;
  background: #f8fafc;
  font-size: 15px;
  font-family: inherit;
  color: #0f172a;
  transition: border-color 0.15s, box-shadow 0.15s, background 0.15s;
}

.field input::placeholder {
  color: #94a3b8;
}

.field input:focus {
  outline: none;
  border-color: #6366f1;
  background: #ffffff;
  box-shadow: 0 0 0 3px rgba(99, 102, 241, 0.18);
}

/* ---------- error ---------- */
.error {
  margin-bottom: 18px;
  padding: 11px 13px;
  border: 1px solid #fecaca;
  border-radius: 10px;
  background: #fef2f2;
  color: #b91c1c;
  font-size: 14px;
}

/* ---------- buttons ---------- */
.btn {
  width: 100%;
  border: none;
  border-radius: 10px;
  padding: 13px 16px;
  font-size: 15px;
  font-weight: 600;
  font-family: inherit;
  cursor: pointer;
  transition: background 0.15s, transform 0.1s, opacity 0.15s;
}

.btn:active {
  transform: translateY(1px);
}

.btn:disabled {
  opacity: 0.65;
  cursor: not-allowed;
}

.btn-primary {
  background: #4f46e5;
  color: #ffffff;
}

.btn-primary:hover:not(:disabled) {
  background: #4338ca;
}

.btn-on-green {
  background: #ffffff;
  color: #15803d;
}

.btn-on-green:hover {
  background: #f0fdf4;
}

/* ---------- hint ---------- */
.hint {
  margin: 20px 0 0;
  text-align: center;
  font-size: 12.5px;
  color: #94a3b8;
}

/* ---------- green success card ---------- */
.success-card {
  text-align: center;
  padding: 36px 22px;
  border-radius: 14px;
  background: linear-gradient(135deg, #22c55e 0%, #16a34a 100%);
  color: #ffffff;
  box-shadow: 0 16px 34px rgba(22, 163, 74, 0.35);
}

.success-icon {
  width: 60px;
  height: 60px;
  margin: 0 auto 16px;
  border-radius: 50%;
  background: rgba(255, 255, 255, 0.2);
  border: 2px solid rgba(255, 255, 255, 0.8);
  font-size: 32px;
  line-height: 56px;
  font-weight: 700;
}

.success-card h1 {
  margin: 0 0 8px;
  font-size: 24px;
  font-weight: 700;
  color: #ffffff;
}

.success-card p {
  margin: 0 0 24px;
  font-size: 15px;
  color: rgba(255, 255, 255, 0.92);
  word-break: break-all;
}
</style>
