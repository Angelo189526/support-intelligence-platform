<script>
export default {
  name: 'CaseDetailView',
  data() {
    return {
    }
  }
}
</script>

<template>
  <v-app class="bg-white">
    <v-app-bar color="white" elevation="0" class="border-b border-gray-200 px-4">
      <template v-slot:prepend>
        <v-btn icon="mdi-arrow-left" variant="text"></v-btn>
      </template>

      <div>
        <v-app-bar-title class="font-bold text-gray-800">Caso #1231</v-app-bar-title>
        <div class="text-caption text-gray-500 ml-4 mt-n1">Ticket Recovery</div>
      </div>

      <v-spacer></v-spacer>

      <template v-slot:append>
        <v-chip color="amber-lighten-4" text-color="amber-darken-4" label size="small" class="mr-2 font-weight-bold" variant="flat">
          En Progreso
        </v-chip>
        <v-avatar color="green-darken-1" size="36">
          <span class="text-white font-bold">S</span>
        </v-avatar>
      </template>
    </v-app-bar>

    <v-main class="bg-gray-50">
      <div class="flex h-full">
        
        <div class="flex-1 overflow-y-auto p-8">
          <div class="max-w-4xl mx-auto">
            
            <v-card class="mb-8 rounded-lg" elevation="0" border color="white">
              <v-card-title class="flex items-center gap-2 pt-4 px-6 text-indigo-darken-2">
                <v-icon size="20">mdi-sparkles</v-icon>
                <span class="text-subtitle-1 font-bold">Información del Caso</span>
              </v-card-title>
              <v-card-text class="px-6 pb-6 mt-2">
                <div class="grid grid-cols-1 md:grid-cols-2 gap-y-4 text-sm">
                  <div class="flex gap-2">
                    <span class="text-gray-500 font-medium">Usuario:</span>
                    <span class="text-gray-800 font-bold">Cliente A</span>
                  </div>
                  <div class="flex gap-2 md:justify-end">
                    <span class="text-gray-500 font-medium">Fecha de creación:</span>
                    <span class="text-gray-800 font-bold">2026-04-06</span>
                  </div>
                  <div class="flex gap-2 items-center">
                    <span class="text-gray-500 font-medium">Prioridad:</span>
                    <v-chip color="red-lighten-5" text-color="red-darken-4" size="x-small" label class="font-weight-black">
                      Alta
                    </v-chip>
                  </div>
                </div>
              </v-card-text>
            </v-card>

            <v-card class="mb-6 rounded-xl" elevation="0" border color="white">
              <v-card-title class="flex items-center gap-2 p-6">
                <v-icon color="indigo-accent-4" size="28">mdi-sparkles</v-icon>
                <span class="text-2xl font-black text-indigo-darken-4">FORMATO - IA</span>
              </v-card-title>

              <v-card-text class="px-6 pb-8 space-y-6">
                <div class="bg-indigo-50 border border-indigo-100 p-4 rounded-lg">
                  <h3 class="text-xs text-indigo-300 font-black uppercase mb-1">CASO:</h3>
                  <p class="text-xl text-indigo-800 font-bold">Ticket Recovery</p>
                </div>

                <div class="border border-gray-100 p-4 rounded-lg bg-white">
                  <h3 class="text-xs text-gray-400 font-black uppercase mb-2">DESCRIPCIÓN:</h3>
                  <p class="text-gray-700 leading-relaxed">Sucede cuando un usuario no puede acceder a su ticket de compra después de realizar una transacción. El ticket no aparece en su cuenta o el enlace de descarga no funciona.</p>
                </div>

                <div class="border border-gray-100 p-4 rounded-lg bg-white">
                  <h3 class="text-xs text-gray-400 font-black uppercase mb-4">CÓMO PROCEDER:</h3>
                  <div class="space-y-4">
                    <div class="flex gap-4">
                      <div class="w-1 bg-indigo-500 rounded-full"></div>
                      <div>
                        <h4 class="font-bold text-indigo-700">1: Recomendado</h4>
                        <p class="text-sm text-gray-600">Verificar el estado de la transacción en el sistema de pagos. Ir a "Transacciones" → buscar por email del cliente → verificar si el pago fue procesado correctamente.</p>
                      </div>
                    </div>
                    <div class="flex gap-4">
                      <div class="w-1 bg-indigo-500 rounded-full"></div>
                      <div>
                        <h4 class="font-bold text-indigo-700">2: Segunda Posibilidad</h4>
                        <p class="text-sm text-gray-600">Revisar la bandeja de spam del correo del cliente. A veces el email con el ticket puede ser filtrado. Solicitar al cliente que revise todas las carpetas de su correo.</p>
                      </div>
                    </div>
                  </div>
                </div>

                <div class="border border-gray-100 p-4 rounded-lg bg-white">
                  <h3 class="text-xs text-gray-400 font-black uppercase mb-3">¿FUNCIONÓ?</h3>
                  <div class="flex gap-4">
                    <v-btn variant="outlined" class="text-none" color="gray-700" prepend-icon="mdi-check-circle-outline">Sí, funcionó</v-btn>
                    <v-btn variant="outlined" class="text-none" color="gray-700" prepend-icon="mdi-close-circle-outline">No funcionó</v-btn>
                  </div>
                </div>

                <div class="border border-gray-100 p-5 rounded-lg bg-white space-y-4">
                  <h3 class="text-xs text-gray-400 font-black uppercase">¿ENCONTRASTE OTRA SOLUCIÓN?</h3>
                  <v-text-field label="1 - Selecciona el caso (Si no existe escríbelo)" variant="outlined" density="compact" hide-details class="bg-white"></v-text-field>
                  <v-text-field label="2 - CAUSA" variant="outlined" density="compact" hide-details class="bg-white"></v-text-field>
                  <v-textarea label="3 - DESCRIPCIÓN" variant="outlined" rows="3" hide-details class="bg-white"></v-textarea>
                  <v-btn color="indigo-darken-3" block size="large" flat class="font-bold">Guardar Documentación</v-btn>
                </div>
              </v-card-text>
            </v-card>
          </div>
        </div>

        <v-navigation-drawer permanent location="right" width="380" color="purple-lighten-5" elevation="0" class="border-l border-purple-100">
          <div class="p-4 bg-purple-600 text-white flex items-center gap-2">
            <v-icon>mdi-forum</v-icon>
            <span class="font-bold">Chat de IA</span>
          </div>
          <div class="p-4">
            <v-card elevation="0" border rounded="lg" class="mb-2">
              <v-card-text class="text-sm">
                <div class="flex items-center gap-2 mb-2">
                  <v-avatar size="24" color="purple-lighten-4">
                    <v-icon size="16" color="purple">mdi-robot</v-icon>
                  </v-avatar>
                  <span class="text-xs font-bold text-purple-700">Asistente IA</span>
                </div>
                ¡Hola! Soy el asistente de IA. Estoy aquí para ayudarte con este caso. ¿En qué puedo asistirte?
                <div class="text-right text-caption text-gray-400 mt-2">12:23:07</div>
              </v-card-text>
            </v-card>
          </div>
        </v-navigation-drawer>
      </div>
    </v-main>
  </v-app>
</template>

<style scoped>
/* Ajustes finos para que se vea igual que el Figma */
:deep(.v-card-title) {
  line-height: 1.2;
}
</style>
