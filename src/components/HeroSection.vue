<script setup>
import { ArrowUpRight, BookOpenText, UsersRound } from "lucide-vue-next";

const { heroImage, firstScreenModules } = defineProps({
  heroImage: { type: String, required: true },
  firstScreenModules: { type: Array, required: true },
});
</script>

<template>
  <section id="top" class="hero-section">
    <div class="hero-copy">
      <p class="eyebrow">高端装备制造联合实验室</p>
      <h1>成员单位手册</h1>
      <p class="hero-lead">
        展示联合实验室基本情况、产业服务能力、分实验室布局、成员单位资源与战略咨询委员会专家力量。
      </p>
      <div class="hero-actions">
        <a href="#members" class="primary-action">
          查看成员单位
          <ArrowUpRight :size="18" />
        </a>
        <a href="#experts" class="secondary-action">查看专家委员</a>
      </div>
      <div class="hero-overview" aria-label="首屏重点信息">
        <a v-for="item in firstScreenModules" :key="item.number" class="overview-card" :href="item.anchor">
          <span class="overview-number">{{ item.number }}</span>
          <component :is="item.icon" :size="22" />
          <strong>{{ item.title }}</strong>
          <small>{{ item.text }}</small>
        </a>
      </div>
    </div>
    <figure class="hero-media">
      <img :src="heroImage" alt="高端装备制造联合实验室揭牌活动现场" />
    </figure>
  </section>
</template>
