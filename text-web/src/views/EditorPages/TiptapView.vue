<script setup lang="ts">
import NavbarDefault from '@/examples/navbars/NavbarDefault.vue';
import { TiptapEditor } from '@/views/EditorPages/Components/tiptap';
import { onMounted, ref } from 'vue';
import { useRouter } from 'vue-router';
import DefaultNavbar from "@/examples/navbars/NavbarDefault.vue";
const route = useRouter().currentRoute;
console.log("当前路由", route);

</script>


<template>
<!--  <NavbarDefault dark transparent class="mt-0" />-->
  <DefaultNavbar :action="{
    route: 'javascript:;',
    color: 'btn-white',
  }" transparent />
  <header class="bg-gradient-blue">
    <div class="container">
      <div class="row justify-content-center">
        <div class="col-lg-8 text-center mx-auto my-6">
          <!-- <h1 class="text-white mb-6 mt-5">
            我的账户
          </h1> -->
        </div>
      </div>
    </div>

  </header>
  <div id="editor" class="row pt-3">
    <div class="col">
      <TiptapEditor :filename="(route.params.filename as string)" />
    </div>
  </div>
</template>

<style scoped>
html,
body {
  height: 100%;
  width: 100%;
  margin: 0;
  padding: 0;
}

#app {
  height: 100%;
  width: 100%;
  padding: 0;
}

#editor {
  position: absolute;
  top: 10vh;
  width: 100%;
  height: 90vh;
  padding: 0;
}

header.bg-gradient-blue {
  background: #3384d8 !important; /* 蓝色背景 */
  height: 60px !important;       /* 固定高度 */

  /* 以下为可选优化项 */
  box-sizing: border-box;        /* 防止padding影响高度 */
  display: flex;                 /* 启用flex布局 */
  align-items: center;           /* 垂直居中子元素 */
}
</style>