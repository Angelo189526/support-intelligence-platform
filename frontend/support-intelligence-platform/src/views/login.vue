<script>
import { useAuthStore } from '../store/auth'
import { useRouter } from 'vue-router'

export default {
  name: 'loginView',
  data() {
    return {
      email: '',
      password: '',
      remember: false,
      loading: false,
      error: null
    }
  },
  setup() {
    const authStore = useAuthStore()
    const router = useRouter()
    return { authStore, router }
  },
  methods: {
    async handleLogin() {
      this.loading = true
      this.error = null
      
      const result = await this.authStore.login(this.email, this.password)
      
      this.loading = false
      
      if (result.success) {
        this.router.push('/analisis-general')
      } else {
        this.error = result.message
      }
    }
  }
}
</script>

<template>
  <div class="w-full bg-gray-100 min-h-screen p-8">
    <div class="max-w-2xl mx-auto">
      <div class="flex items-center justify-between mb-8">
        <div class="flex items-center gap-4">
          <v-btn icon="mdi-arrow-left" variant="text" class="text-gray-800"></v-btn>
          <h1 class="text-2xl font-bold text-gray-800">Iniciar sesión</h1>
        </div>
        <v-avatar color="green" size="large">S</v-avatar>
      </div>

      <v-card class="bg-white shadow-lg">
        <v-card-text class="p-6">
          <div class="mb-6">
            <h2 class="text-lg font-bold text-gray-800 mb-2">Bienvenido de nuevo</h2>
            <p class="text-gray-600 text-sm">Accede a tu panel de soporte con tus credenciales.</p>
          </div>

          <div class="space-y-4">
            <v-text-field
              v-model="email"
              label="Correo electrónico"
              placeholder="ejemplo@correo.com"
              prepend-inner-icon="mdi-email"
              variant="outlined"
            ></v-text-field>

            <v-text-field
              v-model="password"
              type="password"
              label="Contraseña"
              placeholder="••••••••"
              prepend-inner-icon="mdi-lock"
              variant="outlined"
            ></v-text-field>

            <div class="flex items-center justify-between">
              <v-checkbox
                v-model="remember"
                label="Recordarme"
                density="compact"
              ></v-checkbox>
              <a href="#" class="text-sm text-blue-600 hover:underline">¿Olvidaste tu contraseña?</a>
            </div>

            <v-alert v-if="error" type="error" class="mb-4" density="compact">{{ error }}</v-alert>
            <v-btn class="w-full" color="primary" elevation="2" :loading="loading" @click="handleLogin">Entrar</v-btn>
          </div>
        </v-card-text>
      </v-card>

      <div class="mt-6 text-center text-sm text-gray-600">
        ¿No tienes cuenta? <a href="#" class="text-blue-600 hover:underline">Regístrate</a>
      </div>
    </div>
  </div>
</template>
