<template>
  <section class="atlas-page space-y-6 md:space-y-8">
    <div class="grid gap-5 lg:grid-cols-[1.15fr_0.85fr] lg:items-end">
      <div class="atlas-panel atlas-panel-pad">
        <div class="flex items-center justify-between gap-4">
          <p class="atlas-kicker text-emerald-300">每日甄选</p>
          <button
            class="inline-flex items-center gap-1.5 rounded-2xl bg-white/8 px-3 py-1.5 text-xs font-semibold text-white/70 transition hover:bg-white/14 hover:text-white active:scale-95"
            :disabled="loading"
            @click="loadTopAttractions"
          >
            <RefreshCw class="h-3.5 w-3.5" :class="loading ? 'animate-spin' : ''" />
            刷新
          </button>
        </div>
        <h2 class="atlas-title mt-4 max-w-3xl">十个值得出发的理由，每天更新。</h2>
        <p class="atlas-copy mt-5 max-w-2xl">
          综合评分、热度、口碑筛选出的精选目的地，给你最直接的旅行灵感。
        </p>
      </div>

      <div class="atlas-panel-strong atlas-panel-pad">
        <div class="flex items-center justify-between gap-4">
          <div>
            <p class="atlas-kicker text-lime-300">Fast path</p>
            <h3 class="atlas-section-title mt-2">旅行规划助手</h3>
          </div>
          <RouterLink to="/agent" class="atlas-btn-primary">
            <Bot class="h-4 w-4" />
            立即开始
          </RouterLink>
        </div>
        <p class="atlas-copy mt-4">
          输入目的地、天数和偏好，生成可直接执行的时间轴式计划。
        </p>
      </div>
    </div>

    <div v-if="loading" class="grid gap-4 sm:grid-cols-2 xl:grid-cols-3">
      <article v-for="index in 6" :key="index" class="atlas-card overflow-hidden p-4">
        <div class="animate-pulse space-y-4">
          <div class="h-52 rounded-[1.25rem] bg-white/6" />
          <div class="space-y-3">
            <div class="h-3 w-20 rounded-full bg-white/6" />
            <div class="h-5 w-3/4 rounded-full bg-white/6" />
            <div class="h-4 w-full rounded-full bg-white/6" />
            <div class="h-4 w-4/5 rounded-full bg-white/6" />
          </div>
        </div>
      </article>
    </div>

    <div v-else-if="error" class="atlas-state atlas-panel-pad">
      <p class="atlas-state-eyebrow text-red-300">Network error</p>
      <h3 class="atlas-state-title mt-3">数据加载失败</h3>
      <p class="atlas-state-copy">{{ error }}</p>
      <button class="atlas-btn-primary mt-5" type="button" @click="loadTopAttractions">
        重试
      </button>
    </div>

    <div v-else class="grid gap-4 sm:grid-cols-2 xl:grid-cols-3">
      <article
        v-for="(item, index) in attractions"
        :key="item.id"
        class="group atlas-card cursor-pointer overflow-hidden p-4 transition duration-300 hover:-translate-y-1 hover:border-emerald-300/30 hover:bg-slate-900/88"
        @click="openDetail(item.id)"
      >
        <div class="relative overflow-hidden rounded-[1.35rem]">
          <img
            :src="item.thumbnail || item.image"
            :alt="item.name"
            class="h-60 w-full object-cover transition duration-500 group-hover:scale-105"
            loading="lazy"
          />
          <div class="absolute inset-0 bg-gradient-to-t from-slate-950/92 via-slate-950/18 to-transparent" />
          <div class="absolute left-4 top-4 text-5xl font-black tracking-[-0.08em] text-white/24 md:text-6xl">
            {{ String(index + 1).padStart(2, '0') }}
          </div>
          <div class="absolute bottom-4 left-4 right-4 flex items-center justify-between">
            <span class="atlas-badge text-xs text-emerald-200">
              <Star class="h-3.5 w-3.5 fill-current text-emerald-300" />
              {{ item.rating.toFixed(1) }}
            </span>
            <span class="atlas-badge text-xs">点击查看详情</span>
          </div>
        </div>

        <div class="mt-4 space-y-3">
          <h3 class="text-xl font-semibold tracking-[-0.03em] text-white">{{ item.name }}</h3>
          <p class="text-sm leading-6 text-slate-300">{{ item.intro }}</p>
        </div>
      </article>
    </div>
  </section>
</template>

<script setup>
defineOptions({
  name: 'HomeView',
})

import { onMounted, ref } from 'vue'
import { useRouter, RouterLink } from 'vue-router'
import { Bot, RefreshCw, Star } from 'lucide-vue-next'
import { getTopAttractions } from '../api'

const router = useRouter()
const attractions = ref([])
const loading = ref(true)
const error = ref('')

async function loadTopAttractions() {
  loading.value = true
  error.value = ''

  try {
    attractions.value = await getTopAttractions()
  } catch (err) {
    error.value = err instanceof Error ? err.message : '数据加载失败'
  } finally {
    loading.value = false
  }
}

function openDetail(id) {
  router.push(`/detail/${id}`)
}

onMounted(loadTopAttractions)
</script>
