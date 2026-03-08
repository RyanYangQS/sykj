#!/usr/bin/env sh

# 发生错误时终止
set -e

# 清理旧的构建文件
rm -rf dist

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

# 部署到 https://<USERNAME>.github.io/<REPO>
git push -f git@github.com:RyanYangQS/sykj.git pages:gh-pages

cd -
