<script setup>
defineProps({
  memberCount: { type: Number, required: true },
  expertCount: { type: Number, required: true },
  labCount: { type: Number, required: true },
});
</script>

<template>
  <section id="stats" class="section stats-section">
    <div class="stat-item">
      <strong>{{ memberCount }}+</strong>
      <span>成员单位</span>
    </div>
    <div class="stat-item">
      <strong>{{ expertCount }}+</strong>
      <span>专家委员</span>
    </div>
    <div class="stat-item">
      <strong>{{ labCount }}</strong>
      <span>分实验室</span>
    </div>
    <div class="stat-item">
      <strong>2</strong>
      <span>团体标准</span>
    </div>
  </section>
</template>
