<script setup lang="ts">
import { onMounted } from "vue";

// Sections components
import BaseLayout from "@/layouts/sections/components/BaseLayout.vue";

// nav-pills
import setNavPills from "@/assets/js/nav-pills";

import hljs from 'highlight.js';
import 'highlight.js/styles/github-dark-dimmed.css';
import HighlightJs from "./HighlightJs.vue";

const code1 = `# 更新软件包列表
sudo apt update
# 安装8.0最新版本
sudo apt install -y mysql-server-8.0`;
const code2 = `tar -xzf mysql-8.0.34-linux-glibc2.17-x86_64.tar.gz -C /home/grammar
echo 'export PATH=/home/grammar/mysql/bin:$PATH' >> ~/.bashrc
source ~/.bashrc`;
const code3 = `mkdir -p /home/grammar/mysql/data
cd /home/grammar/mysql
bin/mysqld --initialize-insecure --user=grammar --datadir=/home/grammar/mysql/data
bin/mysqld_safe --defaults-file=/home/grammar/mysql/my.cnf --user=grammar &`;
const code4 = `sudo yum install -y gcc
wget http://download.redis.io/releases/redis-6.2.7.tar.gz
tar -xzf redis-6.2.7.tar.gz
cd redis-6.2.7
make
sudo make install`;
const code5 = `echo 'export PATH=/usr/local/bin:$PATH' >> ~/.bashrc
source ~/.bashrc`;
const code6 = `redis-server --protected-mode no &
redis-cli CONFIG SET requirepass "flask"`;
const code7 = `CONFIG set requirepass flask`;
const code8 = `AUTH flask`;
const code9 = `# 假设已安装并配置好 conda
conda create -n cgec_env python=3.10 -y
conda activate cgec_env
# 安装项目依赖
cd /path/to/Flask_API_Demo
pip install -r requirements.txt`;
const code10 = `# 安装 nvm（若已安装可跳过）
curl -o- https://raw.githubusercontent.com/nvm-sh/nvm/v0.39.4/install.sh | bash
source ~/.bashrc
nvm install 20.17.0
nvm use 20.17.0`;
const code11 = `cd /path/to/text-web
npm install
npm run build`;
const code12 = `/path/to/Flask API Demo/config/setting.py
/path/to/Vue Material Kit/src/server/config.ts`;

const code13 = `# 启动mysql
/home/grammar/mysql/bin/mysqld_safe--defaults-file=/home/grammar/mysql/my.cnf -- user=grammar &
# 登录mysql
# mysql -u root -p -S /home/grammar/mysql/mysql.sock
# 启动redis
/home/grammar/redis/src/redis-server & # 登录并配置密码
/home/grammar/redis/src/redis-cli
CONFIG set requirepass <password>`;
const code14 = `cd /path/to/Flask API Demo
python app.py`;
const code15 = `cd /path/to/text-web
npm run dev`;

const code16 = `mysql -u root -S /home/grammar/mysql/mysql.sock
CREATE USER 'root'@'%' IDENTIFIED BY '123456';
GRANT ALL PRIVILEGES ON *.* TO 'root'@'%';
FLUSH PRIVILEGES;`;

const code17 = `npm install -g cnpm --registry=https://registry.npmmirror.com
cnpm install
cnpm run build`;
onMounted(() => {
  setNavPills();
});
</script>
<template>
  <BaseLayout title="部署流程" :breadcrumb="[{ label: '帮助文档', route: '#' }, { label: '部署流程' }]">
    <a style="color: #0D0D0D">本系统的部署流程如下所示，遵循下述的每一步即可将系统部署到服务器上。首先，基础准备是克隆项目。</a>
    <h5 id="安装mysql">安装MySQL</h5>
    <p>首先下载 MySQL Linux通用版本。</p>
    <HighlightJs :code="code1" language="bash" />
    <p>解压并配置环境变量（假设安装在 /home/grammar/mysql）</p>
    <HighlightJs :code="code2" language="bash" />
    <p>启动 MySQL</p>
    <HighlightJs :code="code3" language="sql" />
    <p>连接并配置远程访问</p>
    <HighlightJs :code="code16" language="sql" />
    <h5 id="安装redis">安装redis</h5>
    <p>安装依赖并编译Redis。</p>
    <HighlightJs :code="code4" language="bash" />
    <p>将 redis-server 和 redis-cli 所在目录加入环境变量（如有权限问题可手动设置）。</p>
    <HighlightJs :code="code5" language="bash" />
    <p>启动 Redis 并设置访问密码。</p>
    <HighlightJs :code="code6" language="bash" />
<!--    <p>服务程序启动后使用<code>redis-cli</code>连接redis，并输入下面的命令配置密码验证。</p>-->
<!--    <HighlightJs :code="code7" language="bash" />-->
<!--    <p>之后连接需要输入密码验证，用下面的方法</p>-->
<!--    <HighlightJs :code="code8" language="bash" />-->
    <h5 id="配置python环境">配置python环境</h5>
    <p>下载 miniconda 并添加环境变量，之后安装 python 3.10 版本。切换到项目目录下的 Flask API Demo 目录。</p>
    <HighlightJs :code="code9" language="bash" />
    <h5 id="配置node环境">配置node环境</h5>
    <p>首先安装 nvm，并安装 node20.17.0。</p>
    <HighlightJs :code="code10" language="bash" />
    <p>构建前端项目，假设项目路径为/path/to/text-web。</p>
    <HighlightJs :code="code11" language="bash" />
    <p>如果此过程中出现问题，就换源使用中国镜像的 cnpm。</p>
    <HighlightJs :code="code17" language="bash" />
    <h5 id="修改配置文件">修改配置文件</h5>
    <p>根据实际情况修改下面文件中的配置</p>
    <HighlightJs :code="code12" language="bash" />
    <h5 id="启动项目">启动项目</h5>
    <p>启动数据库</p>
    <HighlightJs :code="code13" language="bash" />
    <p>启动后端</p>
    <HighlightJs :code="code14" language="bash" />
    <p>启动前端</p>
    <HighlightJs :code="code15" language="bash" />
    <p>至此，就可以正常访问项目部署的网页了。</p>
  </BaseLayout>
</template>

<style scoped lang="scss">
p {
  color: black;
  font-weight: normal;
}

ol {
  color: black;
  font-weight: bold;
}

a {
  color: #00bcd4;

  &:hover {
    text-decoration: underline;
  }
}
</style>
