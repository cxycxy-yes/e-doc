<script setup lang="ts">
import { onMounted } from "vue";

// Sections components
import BaseLayout from "@/layouts/sections/components/BaseLayout.vue";

</script>
<template>
  <BaseLayout title="系统分析" :breadcrumb="[{ label: '文档', route: '#' }, { label: '系统分析' }]">
    <div class="border-radius-xl overflow-hidden shadow-lg mb-7 text-black">
      <h2 id="-need-">科研写作的痛点</h2>
      <ul>
        <a>
          在科研领域，学术论文的撰写是研究者展示研究成果、推动学术交流的重要途径。然而，这一过程往往伴随着诸多痛点，严重影响了科研效率与论文质量。
        </a>
        <li>
          <strong>人工校验效率低下：</strong>传统的论文润色方式高度依赖人工，不仅耗时耗力，而且难以保证全面性和准确性。科研人员需要花费大量时间在拼写、语法、标点等基础错误的检查上，这无疑分散了他们对核心研究内容的注意力。
        </li>
        <li>
          <strong>专业语法错误识别困难：</strong>学术论文中往往包含大量专业术语和复杂句式，这些对非母语者或非专业领域的编辑来说，识别并纠正其中的语法错误是一项极具挑战性的任务。即便是母语者，也可能因对某些专业领域的语法规则不熟悉而犯错。
        </li>
        <li>
          <strong>大文本处理能力不足：</strong>随着科研工作的深入，论文篇幅逐渐增加，传统的人工校验方式在处理大文本时显得力不从心，效率低下且容易遗漏错误。
        </li>
      </ul>
      <h2 id="-approach-">技术架构</h2>
      <ul>
        <a>
          针对上述痛点，我们设计了一套基于大语言模型（LLM）的智能文本纠错系统，主要是BaiChuan2-7B模型，旨在通过技术创新提升科研写作效率与质量。
        </a>
        <h3 id="-">前端交互层</h3>
        <ul>
          <li><strong>用户友好界面：</strong>提供直观易用的交互界面，支持HTML与DOCX等多种文本格式输入，降低用户使用门槛。</li>
          <li><strong>实时反馈机制：</strong>用户上传论文后，系统立即进行纠错处理，并实时显示纠错结果，提升用户体验。</li>
        </ul>
        <h3 id="-">后端处理层</h3>
        <ul>
          <li><strong>高性能服务器部署：</strong>系统部署于高性能服务器，确保处理大文本时的稳定性和高效性。</li>
          <li><strong>LLM模型纠错核心：</strong>利用BaiChuan2-7B等LLM模型进行文本纠错，通过深度学习和微调，提升模型在学术论文纠错任务上的性能。</li>
          <li><strong>辅助模型优化：</strong>针对LLM模型表现不佳的任务，调用BERT等小模型进行辅助改进，确保纠错的全面性和准确性。</li>
        </ul>
        <h3 id="-">数据与模型优化层：</h3>
        <ul>
          <li><strong>高质量数据集构建：</strong>构建涵盖拼写错误、语法错误、逻辑错误等多种错误类型的高质量学术论文语病数据集，为模型训练提供有力支撑。</li>
          <li><strong>模型持续优化：</strong>通过定期更新数据集和模型参数，持续优化LLM模型的纠错能力，提升系统性能。</li>
        </ul>
        <h3 id="-">用户管理与安全层</h3>
        <ul>
          <li><strong>用户注册登录：</strong>提供完善的用户注册登录功能，确保用户数据的安全与隐私。</li>
          <li><strong>数据安全存储：</strong>利用数据库技术安全存储用户信息</li>
        </ul>
      </ul>
      <h2 id="-benefit-">市场竞争</h2>
      <ul>
        <a>在智能文本纠错市场，我们面临着来自多个方面的竞争压力。然而，通过深入分析市场现状和用户需求，我们发现了自身的竞争优势和差异化点。</a>
        <h3 id="-">竞品劣势分析</h3>
        <ul>
          <li><strong>误判率高：</strong>部分竞品在处理学术论文等特定领域文本时，误判率较高，影响用户体验。</li>
          <li><strong>专业领域纠错能力有限：</strong>竞品在专业术语和复杂句式的纠错上表现不佳，难以满足科研人员的实际需求。</li>
          <li><strong>大文本处理能力不足：</strong>竞品在处理大文本时效率低下，难以应对科研工作的实际需求。</li>
        </ul>
        <h3 id="-">我们的竞争优势</h3>
        <ul>
          <li><strong>专业性强：</strong>通过训练大量学术论文数据集，系统能够更准确地识别和纠正学术论文中的错误。</li>
          <li><strong>纠错全面：</strong>不仅处理拼写、语法等基础错误，还具备格式和风格修正能力，提升论文的整体质量。</li>
          <li><strong>高效稳定：</strong>依托高性能服务器和LLM模型，系统能够高效稳定地处理大文本，满足科研人员的实际需求。</li>
          <li><strong>用户友好：</strong>提供用户友好的交互界面和实时反馈功能，降低用户的学习成本和使用门槛。</li>
        </ul>
      </ul>
      <h2 id="-competitors-">实施与演进路径</h2>
      <a>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;为了确保智能文本纠错系统的成功实施和持续演进，我们制定了以下实施与演进路径：</a>
      <ul>
        <h3 id="-">系统开发与测试</h3>
        <ul>
          <li>按照技术架构设计进行系统开发，注重代码质量和性能优化。</li>
          <li>完成开发后，进行全面的系统测试，包括功能测试、性能测试、安全测试等，确保系统满足用户需求。</li>
        </ul>
        <h3 id="-">市场推广与用户反馈收集</h3>
        <ul>
          <li>制定市场推广策略，通过线上线下宣传、行业展会参与、定制化方案推出等多种手段进行推广。</li>
          <li>积极收集用户反馈，了解用户对系统的使用体验和意见建议。</li>
        </ul>
        <h3 id="-">持续优化与升级</h3>
        <ul>
          <li>根据用户反馈和市场需求，持续优化系统功能和性能。</li>
          <li>定期更新模型和数据集，提升系统的纠错能力和准确性。</li>
          <li>探索新的应用场景和技术方向，如语义理解、上下文分析等，拓展系统的应用领域和价值。</li>
        </ul>
      </ul>
    </div>
  </BaseLayout>
</template>

<style scoped>
  /* 基础色调 */
:root {
  --primary-blue: #2b6cb0;
  --secondary-blue: #4299e1;
  --accent-orange: #ed8936;
  --bg-gray: #f7fafc;
  --text-dark: #2d3748;
  --text-light: #4a5568;
  --base-font-size: 1.05rem; /* 基础字号放大 */
  --line-height: 1.6; /* 行高缩小 */
}

/* 整体布局 */
.border-radius-xl {
  background: var(--bg-gray);
  border-radius: 1rem;
  box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.1);
}

/* 标题样式 */
h2 {
  color: var(--primary-blue);
  font-size: 1.8rem;
  border-left: 4px solid var(--accent-orange);
  padding-left: 1.5rem;
  margin: 1.5rem 0 1rem;
  line-height: 1.3;
}

h3 {
  color: var(--secondary-blue);
  font-size: 1.4rem;
  margin: 1.2rem 0 0.8rem;
  padding-bottom: 0.5rem;
  border-bottom: 2px dashed #cbd5e0;
  line-height: 1.4;
}

/* 内容卡片 */
ul {
  background: white;
  border-radius: 0.75rem;
  box-shadow: 0 1px 3px rgba(0, 0, 0, 0.1);
  transition: transform 0.2s;
}

ul:hover {
  transform: translateY(-3px);
}

/* 列表项美化 */
li {
  margin: 0.2rem 0 !important; /* 缩小行间距 */
  padding: 0.2rem !important;
  line-height: var(--line-height);
  transition: border-color 0.3s;
}

li:hover {
  border-left-color: var(--secondary-blue);
}

strong {
  color: var(--accent-orange);
  display: block;
  margin-bottom: 0.3rem;
  font-size: 1.1rem;
}

/* 技术架构层级视觉 */
#-approach- ul {
  background: #ebf8ff;
  border: 1px solid #bee3f8;
}

#-approach- h3::before {
  content: "▹";
  color: var(--accent-orange);
  margin-right: 0.5rem;
}

/* 市场竞争模块特殊样式 */
#-benefit- ul {
  background: #fffaf0;
  border: 1px solid #fed7aa;
}

/* 实施路径时间轴效果 */
#-competitors- ul {
  position: relative;
  padding-left: 1.5rem;
}

#-competitors- ul::before {
  content: "";
  position: absolute;
  left: 0;
  top: 0;
  width: 2px;
  height: 100%;
  background: #cbd5e0;
}

/* 文字段落美化 */
a {
  color: var(--text-light);
  display: block;
  line-height: 1.5;
  padding: 1rem 0rem;
  background: #fff;
  border-radius: 0.5rem;
  box-shadow: 0 1px 2px rgba(0, 0, 0, 0.05);
}
</style>