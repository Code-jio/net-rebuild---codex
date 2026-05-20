<script setup>
import { FlaskConical } from "lucide-vue-next";

defineProps({
  labs: { type: Array, required: true },
});
</script>

<template>
  <section id="labs" class="section labs-section">
    <div class="section-heading">
      <span></span>
      <h2>分实验室</h2>
    </div>
    <div class="lab-grid">
      <article v-for="lab in labs" :key="lab.name" class="lab-card">
        <FlaskConical :size="28" />
        <h3>{{ lab.name }}</h3>
        <p class="initiator">{{ lab.initiator }}</p>
        <p>{{ lab.focus }}</p>
        <div class="tag-row">
          <span v-for="tag in lab.tags" :key="tag">{{ tag }}</span>
        </div>
      </article>
    </div>
  </section>
</template>
