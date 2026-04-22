<script>
import { useRouter } from 'vue-router'

export default {
  name: 'caseView',
  data() {
    return {
    }
  }
}
</script>

<template>
    <div class="w-full bg-gray-100 min-h-screen p-8">
      <div class="max-w-6xl mx-auto">
      <!-- Header -->
      <div class="flex items-center justify-between mb-8">
        <div class="flex items-center gap-4">
        <v-btn icon="mdi-arrow-left" variant="text" class="text-gray-800"></v-btn>
        <h1 class="text-2xl font-bold text-gray-800">Panel de Soporte Técnico</h1>
        </div>
        <v-avatar color="green" size="large">S</v-avatar>
      </div>


      <v-card class="mb-6 bg-white">
        <v-card-text class="p-6">
        <div class="flex gap-4 items-center">
          <v-text-field
          placeholder="Buscar por número de caso, título o usuario..."
          prepend-inner-icon="mdi-magnify"
          variant="outlined"
          class="flex-1"
          ></v-text-field>
          <v-select
          placeholder="Filtrar por dificultad"
          :items="['Facil', 'Media', 'Dificil']"
          variant="outlined"
          class="w-40 text-gray-800"
          ></v-select>
          <v-select
          placeholder="Filtrar por local"
          :items="['CRUZ VERDE', 'OXXO', 'GPF']"
          variant="outlined"
          class="w-40 text-gray-800"
          ></v-select>
        </div>
        </v-card-text>
      </v-card>

 
      <div class="space-y-4">
        <h2 class="text-lg font-bold text-gray-800">Casos Recientes (5)</h2>
      <router-link to="/analisis-detallado">
        <v-card v-for="i in 4" :key="i" class="cursor-pointer hover:shadow-lg bg-white">
        <v-card-text class="p-6">
          <div class="flex justify-between items-start">
          <div class="flex-1">
            <div class="flex gap-2 mb-2">
            <span class="text-sm font-bold text-gray-600">#{{ 1234 + i }}</span>
            <v-chip label size="small" color="blue" text-color="white">Estado</v-chip>
            <v-chip label size="small" color="red" text-color="white">Prioridad</v-chip>
            </div>
            <h3 class="text-lg font-bold mb-1">Ticket Recovery</h3>
            <p class="text-gray-600 text-sm mb-3">Usuario no puede recuperar su ticket de compra</p>
            <div class="flex gap-4 text-sm text-gray-600">
            <span class="flex items-center gap-1">👤 Cliente A</span>
            <span class="flex items-center gap-1">📅 2026-04-06</span>
            <span>Asignado a: Juan Pérez</span>
            </div>
          </div>
          <v-icon size="large" color="blue">mdi-information-circle</v-icon>
          </div>
        </v-card-text>
        </v-card>
        </router-link>
      </div>
      </div>
    </div>
</template>
