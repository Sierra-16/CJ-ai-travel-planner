<template>
  <section class="atlas-page grid gap-6 lg:grid-cols-[0.9fr_1.1fr]">
    <aside class="atlas-panel-strong atlas-panel-pad space-y-5">
      <div>
        <p class="atlas-kicker text-emerald-300">Trip agent</p>
        <h2 class="atlas-title mt-4 text-[clamp(2.2rem,4vw,4rem)]">输入你的想法，AI 帮你规划一场完美旅行。</h2>
        <p class="atlas-copy mt-4">
          告诉目的地、天数和偏好，一键生成行程路线、天气预报、住宿推荐和景点图片。
        </p>
      </div>

      <form class="space-y-5" @submit.prevent="handleGeneratePlan">
        <label class="block">
          <span class="text-sm font-semibold text-white">目的地</span>
          <input v-model.trim="form.destination" class="atlas-input" placeholder="例如：成都 / 杭州 / 西安" type="text" />
        </label>

        <label class="block">
          <div class="flex items-center justify-between text-sm font-semibold text-white">
            <span>行程天数</span>
            <span class="text-emerald-300">{{ form.days }} 天</span>
          </div>
          <input v-model.number="form.days" class="atlas-range mt-3 accent-emerald-400" min="1" max="14" type="range" />
        </label>

        <label class="block">
          <span class="text-sm font-semibold text-white">偏好设置</span>
          <input
            v-model.trim="form.preferences"
            class="atlas-input mt-3"
            placeholder="例如：深度文化、美食探索、休闲度假"
            type="text"
          />
        </label>

        <button class="atlas-btn-primary w-full" type="submit" :disabled="loading">
          <Loader2 v-if="loading" class="h-4 w-4 animate-spin" />
          <Sparkles v-else class="h-4 w-4" />
          开始规划
        </button>
      </form>
    </aside>

    <div class="atlas-panel atlas-panel-pad min-h-[36rem]">
      <div v-if="loading" class="flex min-h-[30rem] items-center justify-center text-center">
        <div class="space-y-4">
          <Loader2 class="mx-auto h-10 w-10 animate-spin text-emerald-300" />
          <p class="atlas-state-title">正在生成旅行计划中...</p>
        </div>
      </div>

      <div v-else-if="!result" class="flex min-h-[30rem] items-center justify-center text-center">
        <div class="max-w-md space-y-4">
          <p class="atlas-state-eyebrow text-emerald-300">Welcome</p>
          <h3 class="atlas-state-title">先输入你的旅行条件，系统会给出一份清晰的行程草案。</h3>
          <p class="atlas-state-copy">适合先预览路线骨架，再逐步细化为具体安排。</p>
        </div>
      </div>

      <div v-else ref="resultRef" class="space-y-6">
        <div class="atlas-panel-soft p-4 md:p-5">
          <div class="flex items-center justify-between gap-4">
            <p class="atlas-kicker text-lime-300">Plan overview</p>
            <button
              class="inline-flex items-center gap-1.5 rounded-2xl bg-white/8 px-3 py-1.5 text-xs font-semibold text-white/70 transition hover:bg-white/14 hover:text-white active:scale-95"
              @click="exportPDF"
            >
              <FileDown class="h-3.5 w-3.5" />
              导出 PDF
            </button>
          </div>
          <h3 class="atlas-section-title mt-3">{{ result.destination }}</h3>
          <p class="atlas-copy mt-3">{{ result.welcome || '已生成行程。' }}</p>
          <div class="mt-4 flex flex-wrap gap-2">
            <span class="atlas-badge text-sm">{{ result.days }} 天</span>
            <span class="atlas-badge text-sm">{{ result.tone || '平衡型' }}</span>
            <span v-for="item in result.preferences || []" :key="item" class="atlas-badge text-sm">{{ item }}</span>
          </div>
        </div>

        <div class="space-y-4">
          <article
            v-for="day in result.daysPlan || []"
            :key="day.day"
            class="relative overflow-hidden rounded-[1.5rem] border border-white/8 bg-white/4 p-4 md:p-5"
          >
            <div class="absolute left-0 top-0 h-full w-1 bg-gradient-to-b from-emerald-300 to-lime-300" />
            <div class="pl-5">
              <div class="flex flex-wrap items-center justify-between gap-3">
                <div>
                  <p class="atlas-state-eyebrow text-emerald-300">Day {{ day.day }}</p>
                  <h4 class="mt-2 text-lg font-semibold tracking-[-0.03em] text-white">{{ day.title }}</h4>
                </div>
                <span class="atlas-badge text-sm">{{ day.date }}</span>
              </div>

              <p class="mt-3 text-sm leading-6 text-slate-300">{{ day.summary }}</p>

              <div class="mt-4 grid gap-3">
                <div
                  v-for="item in day.items"
                  :key="`${day.day}-${item.time}`"
                  class="flex items-center gap-3 rounded-2xl bg-slate-950/42 px-4 py-3"
                >
                  <span class="atlas-badge shrink-0 text-xs">{{ item.time }}</span>
                  <div class="min-w-0 flex-1">
                    <p class="text-sm font-semibold text-white">{{ item.emoji }} {{ item.activity }}</p>
                    <p v-if="item.location" class="mt-0.5 truncate text-xs text-slate-500">{{ item.location }}</p>
                  </div>
                  <button
                    v-if="item.location"
                    class="shrink-0 rounded-lg p-1.5 text-slate-500 transition hover:bg-white/8 hover:text-emerald-400"
                    :title="`在地图中查看：${item.location}`"
                    @click="openMap(item.location)"
                  >
                    <MapPin class="h-4 w-4" />
                  </button>
                </div>
              </div>
            </div>
          </article>
        </div>

        <!-- 天气摘要 -->
        <div v-if="result.weather_summary?.length" class="atlas-panel-soft p-4 md:p-5">
          <p class="atlas-kicker text-sky-300">Weather</p>
          <h3 class="atlas-section-title mt-3">天气摘要</h3>
          <div class="mt-4 grid gap-3 sm:grid-cols-2">
            <div
              v-for="w in result.weather_summary"
              :key="w.date"
              class="flex flex-col gap-1 rounded-2xl bg-slate-950/50 px-4 py-3"
            >
              <div class="flex items-center justify-between">
                <span class="text-sm font-semibold text-white">{{ w.date }}</span>
                <span class="text-xs text-slate-400">{{ w.dayweather }} / {{ w.nightweather }}</span>
              </div>
              <div class="flex items-center gap-2 text-xs text-slate-400">
                <span>白天 {{ w.daytemp }}°</span>
                <span>晚上 {{ w.nighttemp }}°</span>
              </div>
              <p class="mt-1 text-xs leading-relaxed text-slate-300">{{ w.suggestion }}</p>
            </div>
          </div>
        </div>

        <!-- 酒店推荐 -->
        <div v-if="result.hotel_recommendations?.length" class="atlas-panel-soft p-4 md:p-5">
          <p class="atlas-kicker text-amber-300">Hotels</p>
          <h3 class="atlas-section-title mt-3">推荐住宿</h3>
          <div class="mt-4 grid gap-4 sm:grid-cols-2">
            <a
              v-for="h in (result.hotel_recommendations || []).slice(0, 4)"
              :key="h.name"
              class="flex gap-4 rounded-2xl bg-slate-950/50 p-3 transition hover:bg-slate-950/70"
              href="#"
            >
              <img
                :src="h.image"
                :alt="h.name"
                class="h-20 w-20 shrink-0 cursor-pointer rounded-xl object-cover transition hover:scale-105"
                @click.stop="openLightbox(h.image)"
                @error="$event.target.style.display='none'"
              />
              <div class="flex flex-col justify-center gap-1 overflow-hidden">
                <p class="truncate text-sm font-semibold text-white">{{ h.name }}</p>
                <div class="flex items-center gap-2 text-xs text-slate-400">
                  <span v-if="h.rating">评分 {{ h.rating }}</span>
                  <span v-if="h.price">价格 {{ h.price }}</span>
                </div>
                <p class="flex items-center gap-1 truncate text-xs text-slate-500">
                  <span class="truncate">{{ h.address || h.reason }}</span>
                  <button
                    v-if="h.address"
                    class="shrink-0 rounded p-0.5 text-slate-500 transition hover:bg-white/8 hover:text-emerald-400"
                    :title="`在地图中查看：${h.address}`"
                    @click.stop="openMap(h.address)"
                  >
                    <MapPin class="h-3.5 w-3.5" />
                  </button>
                </p>
              </div>
            </a>
          </div>
        </div>

        <!-- 景点图片 -->
        <div v-if="result.attraction_image_urls?.length" class="atlas-panel-soft p-4 md:p-5">
          <p class="atlas-kicker text-rose-300">Gallery</p>
          <h3 class="atlas-section-title mt-3">景点图片</h3>
          <div class="mt-4 grid grid-cols-2 gap-3 sm:grid-cols-3">
            <img
              v-for="(url, idx) in result.attraction_image_urls.slice(0, 6)"
              :key="idx"
              :src="url"
              :alt="'景点图 ' + (idx + 1)"
              class="aspect-[4/3] w-full cursor-pointer rounded-2xl object-cover transition hover:scale-105"
              loading="lazy"
              @click="openLightbox(url)"
              @error="$event.target.style.display='none'"
            />
          </div>
        </div>
      </div>
    </div>
  </section>

    <!-- 图片放大灯箱 -->
    <Teleport to="body">
      <div
        v-if="lightboxImage"
        class="fixed inset-0 z-50 flex items-center justify-center bg-black/80 backdrop-blur-sm"
        @click="closeLightbox"
      >
        <button
          class="absolute right-4 top-4 rounded-full bg-white/10 p-2 text-white transition hover:bg-white/20"
          @click="closeLightbox"
        >
          <svg class="h-6 w-6" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24">
            <path d="M6 18L18 6M6 6l12 12" />
          </svg>
        </button>
        <img
          :src="lightboxImage"
          class="max-h-[90vh] max-w-[90vw] rounded-2xl object-contain shadow-2xl"
          @click.stop
        />
      </div>
    </Teleport>
  </template>

<script setup>
import { reactive, ref, watch, onBeforeUnmount } from 'vue'
import { FileDown, Loader2, MapPin, Sparkles } from 'lucide-vue-next'
import { generateTravelPlan } from '../api'

const loading = ref(false)
const result = ref(null)
const resultRef = ref(null)
const lightboxImage = ref(null)

function openLightbox(url) {
  lightboxImage.value = url
}

function closeLightbox() {
  lightboxImage.value = null
}

function openMap(query) {
  if (!query) return
  window.open(`https://uri.amap.com/search?keyword=${encodeURIComponent(query)}&callnative=1`, '_blank')
}

function exportPDF() {
  window.print()
}

function onKeydown(e) {
  if (e.key === 'Escape') closeLightbox()
}

watch(lightboxImage, (val) => {
  if (val) {
    document.addEventListener('keydown', onKeydown)
  } else {
    document.removeEventListener('keydown', onKeydown)
  }
})

onBeforeUnmount(() => {
  document.removeEventListener('keydown', onKeydown)
})

const form = reactive({
  destination: '成都',
  days: 4,
  preferences: '深度文化',
})

async function handleGeneratePlan() {
  loading.value = true

  try {
    result.value = await generateTravelPlan({
      destination: form.destination,
      days: form.days,
      preferences: form.preferences,
    })
  } finally {
    loading.value = false
  }
}
</script>
