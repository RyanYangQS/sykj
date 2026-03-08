#!/usr/bin/env sh

# 发生错误时终止
set -e

# 构建
npm run build

# 进入构建文件夹
cd dist

# 放置 .nojekyll 以绕过 Jekyll 处理
touch .nojekyll

# 如果你要部署到自定义域名
# echo 'www.example.com' > CNAME

git init
git checkout -b pages
git add -A
git commit -m 'deploy'

# 部署到 https://<USERNAME>.gitee.io/<REPO>
# git push -f git@gitee.com:RyanYangQS/sykj.git pages
# 也可以推送到 master 分支的 gh-pages
git push -f git@gitee.com:RyanYangQS/sykj.git pages:pages

cd -
