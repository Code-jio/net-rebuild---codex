<script setup>
import { X } from "lucide-vue-next";

const props = defineProps({
  member: { type: Object, default: null },
  expert: { type: Object, default: null },
});

const emit = defineEmits(["close"]);

function displayMemberSummary(member) {
  return member.summary || member.intro?.[0] || "资料待补充";
}
</script>

<template>
  <div v-if="member || expert" class="modal-backdrop" role="presentation" @click.self="emit('close')">
    <article class="detail-panel" role="dialog" aria-modal="true">
      <button class="icon-close" type="button" aria-label="关闭详情" @click="emit('close')">
        <X :size="22" />
      </button>

      <template v-if="member">
        <p class="eyebrow detail-eyebrow">{{ member.category }} · {{ member.location || "地区待补充" }}</p>
        <h2>{{ member.name }}</h2>
        <p class="detail-lead">{{ displayMemberSummary(member) }}</p>
        <div class="tag-row detail-tags">
          <span v-for="keyword in member.keywords" :key="keyword">{{ keyword }}</span>
        </div>
        <div class="detail-meta-grid">
          <div>
            <strong>单位性质</strong>
            <span>{{ member.nature || "待补充" }}</span>
          </div>
          <div>
            <strong>资料来源</strong>
            <span>{{ member.sourceNote || "成员单位资料" }}</span>
          </div>
          <div>
            <strong>视觉资料</strong>
            <span>{{ member.media.aiImageStatus }}</span>
          </div>
          <div>
            <strong>联系方式</strong>
            <span>默认隐藏，后台字段已预留</span>
          </div>
        </div>
        <section v-if="member.intro.length" class="detail-copy">
          <h3>单位介绍</h3>
          <p v-for="paragraph in member.intro" :key="paragraph">{{ paragraph }}</p>
        </section>
      </template>

      <template v-else-if="expert">
        <p class="eyebrow detail-eyebrow">战略咨询委员会专家</p>
        <h2>{{ expert.name }}</h2>
        <p class="detail-lead">{{ expert.organization }}</p>
        <div class="detail-meta-grid expert-detail-grid">
          <div>
            <strong>职务 / 职称</strong>
            <span>{{ expert.role || "待补充" }}</span>
          </div>
          <div>
            <strong>专业方向</strong>
            <span>{{ expert.expertise || "待补充" }}</span>
          </div>
          <div v-if="expert.notes">
            <strong>备注</strong>
            <span>{{ expert.notes }}</span>
          </div>
        </div>
      </template>
    </article>
  </div>
</template>
