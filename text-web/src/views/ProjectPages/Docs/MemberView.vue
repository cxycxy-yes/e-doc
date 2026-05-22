<script setup lang="ts">
import { onMounted } from "vue";

// Sections components
import BaseLayout from "@/layouts/sections/components/BaseLayout.vue";

</script>
<template>
  <BaseLayout title="成员介绍" :breadcrumb="[{ label: '文档', route: '#' }, { label: '成员介绍' }]">

  </BaseLayout>
</template>