import { computed, ref } from 'vue'
import { createMockPlan, travelStore } from '../store/travel'

const wait = (ms) => new Promise((resolve) => window.setTimeout(resolve, ms))

export function useTravelData() {
  const loading = ref(false)
  const error = ref('')
  const attractions = computed(() => [...travelStore.attractions].sort((a, b) => b.rating - a.rating))

  function getAttractionById(id) {
    return travelStore.attractions.find((item) => item.id === id)
  }

  async function generateTravelPlan(payload) {
    loading.value = true
    error.value = ''

    try {
      await wait(1200)
      return createMockPlan(payload)
    } catch (err) {
      error.value = err instanceof Error ? err.message : '行程生成失败'
      throw err
    } finally {
      loading.value = false
    }
  }

  return {
    loading,
    error,
    attractions,
    getAttractionById,
    generateTravelPlan,
  }
}
