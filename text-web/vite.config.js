import { fileURLToPath, URL } from "url";
import { defineConfig } from "vite";
import vue from "@vitejs/plugin-vue";

// 使用动态导入
let pluginRewriteAll;
(async () => {
  pluginRewriteAll = (await import("vite-plugin-rewrite-all")).default;
})();

export default defineConfig({
  plugins: [
    vue(),
    // 确保动态导入成功后再使用 pluginRewriteAll
    pluginRewriteAll ? pluginRewriteAll() : null
  ].filter(Boolean),
  resolve: {
    alias: {
      "@": fileURLToPath(new URL("./src", import.meta.url)),
    },
  },
  build: { chunkSizeWarningLimit: 1600 },
});
