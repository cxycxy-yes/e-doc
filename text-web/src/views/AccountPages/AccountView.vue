<script setup lang="ts">
import { reactive, onMounted } from "vue";
import { RouterView, RouterLink, useRouter } from "vue-router";
// Vue Material Kit
import DefaultNavbar from "@/examples/navbars/NavbarDefault.vue";
import DefaultFooter from "@/examples/footers/FooterDefault.vue";

onMounted(() => {

});

</script>

<template>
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
  <div class="card card-body shadow-xl account-info mx-8  account-top">
    <div class="container" style="margin-top: 80px;margin-left: 15px">
      <div class="row">
        <div class="col-2 text-center">
          <nav id="sidebarMenu" class="h-100 flex-column align-items-stretch pe-4 border-end">
            <div class="position-sticky">
              <div class="list-group list-group-flush mx-2">
                <RouterLink :to="{ name: 'profile' }" replace class="list-group-item list-group-item-action py-2 link-hover shadow-lg"
                  :class="{ active: $router.currentRoute.value.name == 'profile' }">
                  信息
                </RouterLink>
                <RouterLink :to="{ name: 'document' }" replace class="list-group-item list-group-item-action py-2 link-hover shadow-lg"
                  :class="{ active: $router.currentRoute.value.name == 'document' }">
                  文档
                </RouterLink>
<!--                <a :to="{ name: 'setting' }" replace class="list-group-item list-group-item-action py-2">-->
<!--                  &lt;!&ndash; TODO setting page &ndash;&gt;-->
<!--                  设置-->
<!--                </a>-->
              </div>
            </div>
          </nav>
        </div>
        <div class="col-10">
          <RouterView />
        </div>
      </div>
    </div>
  </div>
  <div class="mb-6" />
</template>

<style scoped>
.account-info {
  min-height: 720px;
}

.account-top{
  margin-top: 20px;
}

/*鼠标悬浮上去颜色变灰，轻微放大，字体加粗*/
.link-hover {
  --bg-color: white; /* Bootstrap绿色 */
  --text-color: #212529; /* Bootstrap黑色 */

  background-color: var(--bg-color) !important;
  color: var(--text-color) !important;
  font-size: 22px;
  margin-bottom: 30px;
  transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
  position: relative;
  border-color: white!important;
  border-radius: 5px;
  z-index: 1;
}

.link-hover:hover {
  transform: scale(1.1);
  background-color: #eceded !important;
  color: #3384d8!important;
  font-weight: bold;
  z-index: 2;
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