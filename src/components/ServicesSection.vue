<script setup>
defineProps({
  services: { type: Array, required: true },
});
</script>

<template>
  <section id="services" class="section services-section">
    <div class="section-heading">
      <span></span>
      <h2>产业服务</h2>
    </div>
    <div class="service-grid">
      <article v-for="service in services" :key="service[0]" class="service-card">
        <h3>{{ service[0] }}</h3>
        <p>{{ service[1] }}</p>
      </article>
    </div>
  </section>
</template>
