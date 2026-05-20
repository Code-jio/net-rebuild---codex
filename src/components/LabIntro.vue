<script setup>
import { Network } from "lucide-vue-next";
</script>

<template>
  <section id="lab" class="section lab-intro">
    <div class="section-heading">
      <span></span>
      <h2>联合实验室和组织架构</h2>
    </div>
    <div class="intro-layout">
      <div class="intro-text">
        <h3>智能制造测试验证与评价工业和信息化部重点实验室高端装备制造联合实验室</h3>
        <p>
          高端装备制造联合实验室于 2024 年 12 月在江北区正式揭牌，由智能制造测试验证与评价工业和信息化部重点实验室和中国航空学会联合建设，共同探索"国家级产业平台 + 专业学术组织 + 地方政府"产研融合新模式。
        </p>
        <p>
          实验室聚焦高端装备制造关键技术，搭建集技术研发、测试验证、成果转化、标准制定、人才培育于一体的开放式协同创新平台。
        </p>
      </div>
      <div class="org-map" aria-label="联合实验室组织架构">
        <div class="org-center">
          <Network :size="26" />
          <span>联合实验室</span>
        </div>
        <div class="org-node node-a">工信部重点实验室</div>
        <div class="org-node node-b">中国航空学会</div>
        <div class="org-node node-c">地方政府</div>
        <div class="org-node node-d">成员单位</div>
        <div class="org-node node-e">战略咨询委员会</div>
        <div class="org-node node-f">分实验室</div>
      </div>
    </div>
  </section>
</template>
