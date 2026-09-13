# shawnxyb.github.io

轻量个人作品集，部署于 https://shawnxyb.github.io/ 。无前端依赖、无远程字体、无运行时 API 请求。

## 本地预览

```sh
python3 -m http.server 8000
```

访问 http://localhost:8000/ 和 http://localhost:8000/projects/ 。

## 更新内容

项目数据统一位于 `data/projects.json`。修改后运行：

```sh
python3 scripts/build.py
```

将生成的两份 HTML 一起提交。页面在禁用 JavaScript 时仍完整展示所有项目；JavaScript 渐进增强主题、分类和搜索。全局样式在 `css/style.css`，公共交互在 `js/`。

## 内容来源

2026-09-13 核对 GitHub 公开仓库及新增项目 README：补充链路预测和 MATLAB 课程实验，移除当前未公开的 DataStructure-Notes 入口。首页展示三个精选项目，项目页展示八个公开仓库。

## 发布

保持现有 GitHub Pages 分支发布方式；无需 Node.js 或额外构建服务。项目数据生成只使用 Python 标准库。
