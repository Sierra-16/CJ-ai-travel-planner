<template>
  <section v-if="loading" class="atlas-page">
    <div class="atlas-state atlas-panel-pad animate-pulse">
      <div class="h-[28rem] rounded-[1.75rem] bg-white/6" />
      <div class="mt-6 space-y-3">
        <div class="h-4 w-24 rounded-full bg-white/6" />
        <div class="h-8 w-2/3 rounded-full bg-white/6" />
        <div class="h-4 w-full rounded-full bg-white/6" />
      </div>
    </div>
  </section>

  <section v-else-if="detail" class="space-y-6 md:space-y-8">
    <div class="relative min-h-[24rem] overflow-hidden md:min-h-[32rem]">
      <img :src="detail.image" :alt="detail.name" class="absolute inset-0 h-full w-full object-cover" />
      <div class="absolute inset-0 bg-gradient-to-t from-slate-950 via-slate-950/40 to-transparent" />

      <div class="absolute left-0 right-0 top-0 z-10 px-4 pt-4 md:px-6 md:pt-6">
        <div class="mx-auto flex w-full max-w-[1440px] justify-start">
          <button class="atlas-btn-secondary backdrop-blur-xl" type="button" @click="goBack">
            <ArrowLeft class="h-4 w-4" />
            返回
          </button>
        </div>
      </div>

      <div class="absolute bottom-0 left-0 right-0">
        <div class="atlas-page pb-8 md:pb-12">
          <div class="max-w-3xl space-y-4 text-white">
            <p class="atlas-kicker text-emerald-300">Destination detail</p>
            <h2 class="atlas-title">{{ detail.name }}</h2>
            <p class="max-w-2xl text-sm leading-7 text-slate-200 md:text-base">{{ detail.intro }}</p>
          </div>
        </div>
      </div>
    </div>

    <div class="atlas-page grid gap-5 lg:grid-cols-[2fr_1fr]">
      <article class="atlas-panel atlas-panel-pad space-y-6">
        <div>
          <p class="atlas-kicker text-lime-300">About</p>
          <h3 class="atlas-section-title mt-3">详细介绍</h3>
          <p class="atlas-copy mt-4">{{ detail.story }}</p>
        </div>

        <div>
          <p class="atlas-kicker text-lime-300">Travel tips</p>
          <h3 class="atlas-section-title mt-3">游玩建议</h3>
          <div class="mt-4 grid gap-3 sm:grid-cols-2">
            <div class="atlas-panel-soft p-4">
              <p class="text-sm font-semibold text-white">最佳游览时间</p>
              <p class="mt-2 text-sm leading-6 text-slate-300">{{ detail.bestTime }}</p>
            </div>
            <div class="atlas-panel-soft p-4">
              <p class="text-sm font-semibold text-white">交通建议</p>
              <p class="mt-2 text-sm leading-6 text-slate-300">{{ detail.transport }}</p>
            </div>
            <div class="atlas-panel-soft p-4 sm:col-span-2">
              <p class="text-sm font-semibold text-white">核心标签</p>
              <div class="mt-3 flex flex-wrap gap-2">
                <span
                  v-for="tag in tags"
                  :key="tag"
                  class="atlas-badge text-sm"
                >
                  {{ tag }}
                </span>
              </div>
            </div>
          </div>
        </div>
      </article>

      <aside class="atlas-panel-strong atlas-panel-pad space-y-4">
        <div class="atlas-image-frame">
          <img :src="detail.thumbnail || detail.image" :alt="detail.name" class="h-56 w-full object-cover" />
        </div>

        <div class="grid gap-3">
          <div class="atlas-panel-soft p-4">
            <p class="text-xs uppercase tracking-[0.24em] text-slate-400">门票</p>
            <p class="mt-2 text-base font-semibold text-white">{{ detail.ticket }}</p>
          </div>
          <div class="atlas-panel-soft p-4">
            <p class="text-xs uppercase tracking-[0.24em] text-slate-400">营业时间</p>
            <p class="mt-2 text-base font-semibold text-white">{{ detail.openTime }}</p>
          </div>
          <div class="atlas-panel-soft p-4">
            <p class="text-xs uppercase tracking-[0.24em] text-slate-400">地理位置</p>
            <p class="mt-2 text-base font-semibold text-white">{{ detail.location }}</p>
            <p class="mt-1 text-sm leading-6 text-slate-300">{{ detail.address }}</p>
          </div>
          <div v-if="sourceLink" class="atlas-panel-soft p-4">
            <p class="text-xs uppercase tracking-[0.24em] text-slate-400">来源</p>
            <a
              :href="sourceLink"
              class="mt-2 inline-flex items-center gap-2 text-base font-semibold text-emerald-300 transition hover:text-emerald-200 hover:underline"
              target="_blank"
              rel="noreferrer"
            >
              景点来源
              <ArrowUpRight class="h-4 w-4" />
            </a>
          </div>
        </div>
      </aside>
    </div>
  </section>

  <section v-else class="atlas-page">
    <div class="atlas-state atlas-panel-pad">
      <p class="atlas-state-eyebrow text-red-300">Not found</p>
      <h3 class="atlas-state-title mt-3">景点信息不存在</h3>
      <p class="atlas-state-copy">请返回首页重新选择一个景点。</p>
      <RouterLink to="/" class="atlas-btn-primary mt-5">返回首页</RouterLink>
    </div>
  </section>
</template>

<script setup>
import { computed, onMounted, ref, watch } from 'vue'
import { useRoute, useRouter, RouterLink } from 'vue-router'
import { ArrowLeft, ArrowUpRight } from 'lucide-vue-next'
import { getAttractionDetail } from '../api'

const route = useRoute()
const router = useRouter()
const loading = ref(true)
const detail = ref(null)

const routeId = computed(() => String(route.params.id || ''))
const tags = computed(() => String(detail.value?.highlight || '').split('、').filter(Boolean))
const sourceLink = computed(() => detail.value?.detail_url || '')

async function loadDetail() {
  loading.value = true
  detail.value = null

  try {
    detail.value = await getAttractionDetail(routeId.value)
  } finally {
    loading.value = false
  }
}

function goBack() {
  if (window.history.length > 1) {
    router.back()
    return
  }

  router.push('/')
}

onMounted(loadDetail)
watch(routeId, loadDetail)
</script>
