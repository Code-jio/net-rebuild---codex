<script setup>
import { computed, ref } from "vue";
import { ArrowUpRight, BookOpenText, Search, Sparkles, UsersRound } from "lucide-vue-next";

const props = defineProps({
  experts: { type: Array, required: true },
});

const emit = defineEmits(["select-expert"]);

const expertSearchText = ref("");
const showAllExperts = ref(false);

const filteredExperts = computed(() => {
  const text = expertSearchText.value.trim().toLowerCase();
  if (!text) return props.experts;
  return props.experts.filter((expert) => {
    const textSource = [expert.name, expert.organization, expert.role, expert.expertise, expert.notes]
      .join(" ")
      .toLowerCase();
    return textSource.includes(text);
  });
});

const visibleExperts = computed(() => {
  if (showAllExperts.value || expertSearchText.value.trim()) {
    return filteredExperts.value;
  }
  return filteredExperts.value.slice(0, 12);
});
</script>

<template>
  <section id="experts" class="section experts-section">
    <div class="section-heading">
      <span></span>
      <h2>战略咨询委员会专家</h2>
    </div>
    <div class="expert-summary">
      <div>
        <UsersRound :size="30" />
        <strong>{{ experts.length }} 位专家委员</strong>
        <p>专家资料可先做概览展示，后续补充职务职称与专业方向。</p>
      </div>
      <div>
        <BookOpenText :size="30" />
        <strong>智库支撑</strong>
        <p>围绕政策研判、产业趋势、技术咨询和人才培养提供专业支持。</p>
      </div>
    </div>
    <div class="expert-tools">
      <label class="search-box">
        <Search :size="18" />
        <input v-model="expertSearchText" type="search" placeholder="搜索专家姓名、单位、职务或专业方向" />
      </label>
      <span class="expert-meta">当前显示 {{ visibleExperts.length }} / {{ filteredExperts.length }} 位专家</span>
      <button v-if="!expertSearchText" class="ghost-action" type="button" @click="showAllExperts = !showAllExperts">
        {{ showAllExperts ? "收起专家列表" : "展开全部专家" }}
      </button>
    </div>
    <div class="expert-grid">
      <article v-for="expert in visibleExperts" :key="expert.id" class="expert-card">
        <Sparkles :size="18" />
        <h3>{{ expert.name }}</h3>
        <p>{{ expert.organization }}</p>
        <p class="expert-role">{{ expert.role || "职务职称待补充" }}</p>
        <span>{{ expert.expertise || "专业方向待补充" }}</span>
        <button class="detail-button compact" type="button" @click="emit('select-expert', expert)">
          查看详情
          <ArrowUpRight :size="15" />
        </button>
      </article>
    </div>
  </section>
</template>
