import { onBeforeUnmount, onMounted, ref } from 'vue'

export function useScrollDirection() {
  const hidden = ref(false)
  let lastScrollY = 0

  const onScroll = () => {
    const currentY = window.scrollY || 0
    hidden.value = currentY > lastScrollY && currentY > 48
    lastScrollY = currentY
  }

  onMounted(() => {
    lastScrollY = window.scrollY || 0
    window.addEventListener('scroll', onScroll, { passive: true })
  })

  onBeforeUnmount(() => {
    window.removeEventListener('scroll', onScroll)
  })

  return {
    hidden,
  }
}
