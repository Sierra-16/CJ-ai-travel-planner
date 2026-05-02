<template>
  <header
    class="fixed left-0 right-0 top-0 z-40 transition duration-300 ease-out"
    :class="hidden ? '-translate-y-full opacity-0' : 'translate-y-0 opacity-100'"
  >
    <div class="mx-auto w-full max-w-[1400px] px-4 pt-4">
      <div class="flex items-center justify-between rounded-[1.75rem] border border-white/10 bg-slate-950/78 px-4 py-3 shadow-[0_18px_50px_rgba(2,6,23,0.28)] backdrop-blur-2xl md:px-6">
        <RouterLink to="/" class="flex items-center gap-3 transition active:scale-95">
          <div class="flex h-11 w-11 items-center justify-center rounded-2xl bg-emerald-400 text-slate-950 shadow-[0_12px_30px_rgba(16,185,129,0.28)]">
            <MapPin class="h-5 w-5" />
          </div>
          <div>
            <p class="atlas-kicker text-white/45">AI Travel Planner</p>
            <h1 class="mt-0.5 text-sm font-semibold tracking-tight text-white md:text-base">{{ title }}</h1>
          </div>
        </RouterLink>

        <div class="hidden items-center gap-2 md:flex">
          <RouterLink
            v-for="link in links"
            :key="link.to"
            :to="link.to"
            class="rounded-3xl px-4 py-2 text-sm font-semibold tracking-tight text-white/70 transition hover:bg-white/8 active:scale-95"
            :class="link.activeClass"
          >
            {{ link.label }}
          </RouterLink>

        </div>
      </div>
    </div>
  </header>
</template>

<script setup>
import { computed } from 'vue'
import { RouterLink, useRoute } from 'vue-router'
import { MapPin } from 'lucide-vue-next'
import { useScrollDirection } from '../composables/useScrollDirection'

const props = defineProps({
  title: {
    type: String,
    default: '智能旅行规划助手',
  },
})

const route = useRoute()
const { hidden } = useScrollDirection()

const links = computed(() => [
  {
    to: '/',
    label: '主页',
    activeClass: route.path === '/' ? 'bg-emerald-400 text-slate-950 hover:bg-emerald-400' : '',
  },
  {
    to: '/agent',
    label: '旅行助手',
    activeClass: route.path.startsWith('/agent') ? 'bg-emerald-400 text-slate-950 hover:bg-emerald-400' : '',
  },
])
</script>
