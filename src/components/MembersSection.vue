<script setup>
import { computed, ref } from "vue";
import { ArrowUpRight, Building2, Factory, FlaskConical, GraduationCap, Search, ShieldCheck } from "lucide-vue-next";

const props = defineProps({
  members: { type: Array, required: true },
});

const emit = defineEmits(["select-member"]);

const categoryMeta = {
  全部: { label: "全部", icon: Building2 },
  高校: { label: "高校", icon: GraduationCap },
  研究院: { label: "研究院", icon: FlaskConical },
  企业: { label: "企业", icon: Factory },
};

const searchText = ref("");
const activeCategory = ref("全部");
const activeKeyword = ref("");

const keywordPool = computed(() => {
  const counts = new Map();
  props.members.forEach((member) => {
    member.keywords.slice(0, 6).forEach((keyword) => {
      counts.set(keyword, (counts.get(keyword) || 0) + 1);
    });
  });
  return Array.from(counts.entries())
    .sort((a, b) => b[1] - a[1])
    .slice(0, 18)
    .map(([keyword]) => keyword);
});

const filteredMembers = computed(() => {
  const text = searchText.value.trim().toLowerCase();
  return props.members.filter((member) => {
    const categoryMatch = activeCategory.value === "全部" || member.category === activeCategory.value;
    const keywordMatch = !activeKeyword.value || member.keywords.includes(activeKeyword.value);
    const textSource = [member.name, member.summary, member.location, member.nature, ...member.keywords]
      .join(" ")
      .toLowerCase();
    return categoryMatch && keywordMatch && (!text || textSource.includes(text));
  });
});

const categoryCounts = computed(() => {
  const counts = { 全部: props.members.length, 高校: 0, 研究院: 0, 企业: 0 };
  props.members.forEach((member) => {
    counts[member.category] = (counts[member.category] || 0) + 1;
  });
  return counts;
});

function setKeyword(keyword) {
  activeKeyword.value = activeKeyword.value === keyword ? "" : keyword;
}

function displayMemberSummary(member) {
  return member.summary || member.intro?.[0] || "资料待补充";
}
</script>

<template>
  <section id="members" class="section members-section">
    <div class="section-heading">
      <span></span>
      <h2>成员单位</h2>
    </div>
    <div class="tool-bar">
      <label class="search-box">
        <Search :size="18" />
        <input v-model="searchText" type="search" placeholder="搜索单位名称、地区或关键词" />
      </label>
      <div class="category-tabs">
        <button
          v-for="meta in categoryMeta"
          :key="meta.label"
          :class="{ active: activeCategory === meta.label }"
          type="button"
          @click="activeCategory = meta.label"
        >
          <component :is="meta.icon" :size="16" />
          {{ meta.label }} {{ categoryCounts[meta.label] || 0 }}
        </button>
      </div>
    </div>
    <div class="keyword-row">
      <button
        v-for="keyword in keywordPool"
        :key="keyword"
        :class="{ active: activeKeyword === keyword }"
        type="button"
        @click="setKeyword(keyword)"
      >
        {{ keyword }}
      </button>
    </div>
    <div class="member-grid">
      <article v-for="member in filteredMembers" :key="member.id" class="member-card">
        <div class="card-topline">
          <span>{{ member.category }}</span>
          <span>{{ member.location || "地区待补充" }}</span>
        </div>
        <h3>{{ member.name }}</h3>
        <p>{{ displayMemberSummary(member) }}</p>
        <div class="tag-row">
          <span v-for="keyword in member.keywords.slice(0, 4)" :key="keyword">{{ keyword }}</span>
        </div>
        <div class="member-card-footer">
          <div class="hidden-contact">
            <ShieldCheck :size="16" />
            联系方式默认隐藏
          </div>
          <button class="detail-button" type="button" @click="emit('select-member', member)">
            查看详情
            <ArrowUpRight :size="16" />
          </button>
        </div>
      </article>
    </div>
  </section>
</template>
