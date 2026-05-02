<template>
  <div class="atlas-shell">
    <SiteHeader />

    <main class="atlas-app-main">
      <router-view v-slot="{ Component, route }">
        <keep-alive include="HomeView">
          <component :is="Component" :key="route.name" />
        </keep-alive>
      </router-view>
    </main>
  </div>
</template>

<script setup>
import SiteHeader from './components/SiteHeader.vue'
</script>
