<script setup>
import { ref } from "vue";
import {
  Factory,
  FlaskConical,
  Network,
  UsersRound,
} from "lucide-vue-next";
import members from "../data/members.json";
import experts from "../data/experts.json";
import SiteHeader from "./components/SiteHeader.vue";
import HeroSection from "./components/HeroSection.vue";
import LabIntro from "./components/LabIntro.vue";
import ServicesSection from "./components/ServicesSection.vue";
import StatsSection from "./components/StatsSection.vue";
import LabsSection from "./components/LabsSection.vue";
import MembersSection from "./components/MembersSection.vue";
import ExpertsSection from "./components/ExpertsSection.vue";
import DetailPanel from "./components/DetailPanel.vue";

const heroImage = "/assets/resource/lab-page-3-image-2.jpg";

const services = [
  ["交流合作平台", "搭建全方位、多层次交流合作平台，汇集优势资源、共享科研成果。"],
  ["政策赋能", "协助企业编制团标、国标，辅导重大技术专项、课题和人才项目申报。"],
  ["航展展示", "组织优质企业集中亮相，助力核心产品对接航空制造商、运营商和采购商。"],
  ["趋势分析预测", "搜集分析国内外产业信息，发布高端装备制造趋势报告和年度报告。"],
  ["测试验证评价", "提供智能制造诊断评估、建设咨询、中试平台和场景验证服务。"],
  ["技术资料库", "依托产业信息中心技术资料库，提供目录摘要查询和报告下载服务。"],
  ["技术交流推广", "组织高峰论坛、学术会议、技术沙龙、成果展示和人才交流活动。"],
  ["人才需求对接", "协助企业与高校、职业培训机构合作，共培行业专业技术人才。"],
  ["资源合作对接", "整合优质资源，精准对接企业需求与潜在合作方，降低沟通成本。"],
];

const firstScreenModules = [
  {
    number: "01",
    title: "联合实验室和组织架构",
    text: "先交代建设背景、共建关系与组织协同方式。",
    anchor: "#lab",
    icon: Network,
  },
  {
    number: "02",
    title: "产业服务",
    text: "9 项产业服务优先展示，突出联合实验室对外服务能力。",
    anchor: "#services",
    icon: Factory,
  },
  {
    number: "03",
    title: "核心数据",
    text: "成员单位、专家委员、分实验室等关键规模信息集中呈现。",
    anchor: "#stats",
    icon: UsersRound,
  },
  {
    number: "04",
    title: "分实验室",
    text: "展示分实验室方向、发起单位与重点技术场景。",
    anchor: "#labs",
    icon: FlaskConical,
  },
];

const labs = [
  {
    name: "先进动力系统分实验室",
    initiator: "浙江华擎航空发动机科技有限公司",
    focus: "eVTOL 先进动力系统、起发一体化电机、涡轮发电耦合集成。",
    tags: ["先进动力", "eVTOL", "低空经济"],
  },
  {
    name: "先进磁场与装备系统分实验室",
    initiator: "宁波兴隆磁性技术有限公司",
    focus: "磁场发生、测量与磁性材料性能研究，服务高端装备与新能源汽车。",
    tags: ["磁性材料", "测量装备", "智能化"],
  },
  {
    name: "高效驱动轴智能制造分实验室",
    initiator: "浙江向隆机械有限公司",
    focus: "面向新能源汽车与高端装备的高效驱动轴智能制造技术研发。",
    tags: ["智能制造", "新能源汽车", "中试验证"],
  },
];

const selectedMember = ref(null);
const selectedExpert = ref(null);

function closeDetail() {
  selectedMember.value = null;
  selectedExpert.value = null;
}
</script>

<template>
  <main>
    <SiteHeader />
    <HeroSection :heroImage="heroImage" :firstScreenModules="firstScreenModules" />
    <LabIntro />
    <ServicesSection :services="services" />
    <StatsSection :memberCount="members.length" :expertCount="experts.length" :labCount="labs.length" />
    <LabsSection :labs="labs" />
    <MembersSection :members="members" @select-member="selectedMember = $event" />
    <ExpertsSection :experts="experts" @select-expert="selectedExpert = $event" />
    <DetailPanel :member="selectedMember" :expert="selectedExpert" @close="closeDetail" />
  </main>
</template>
