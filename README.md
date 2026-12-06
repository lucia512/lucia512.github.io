# 明辨 · AI 素养课堂

两位教师的 AI 素养课教学成果展示站，使用 **Vue 3 + Vite** 构建。所有教学文件都可以直接在浏览器中预览：PPT 逐页转为网页图片，Word 文档转为可读网页，互动 HTML 应用内嵌运行，美篇二维码支持放大扫码。

![首页](docs/screens/home.png)

## 内容

- **首页**：两节课的入口、课程主线、教师语录
- **教师主页**（2 位）
  - 杨来颜 · 定安县仙沟思源实验学校 · 四年级《慧眼辨真假 理性用AI》
  - 刘芳 · 海南华侨中学附属定安中学 · 九年级《摘掉AI的「有色眼镜」》
- **16 项在线资源**
  - 67 页教学课件（32 + 35），带缩略图、键盘切换与全屏
  - 10 份 Word 教学文档，保留表格、图片、字号层级，支持下载 DOCX
  - 2 个互动 HTML 应用（AI 体检小助手 / 真相验证实验室）
  - 5 张美篇二维码，支持放大与切换

## 本地运行

需要 Node.js 20.19+ 与 pnpm。

```bash
pnpm install
pnpm dev        # http://127.0.0.1:5180
pnpm build      # 输出到 dist/
pnpm preview    # 本地预览生产构建
```

如果不想安装 Node，构建完成后可以双击 `preview.cmd`（Windows + Python 3），它会在 `http://127.0.0.1:8080/` 启动 `dist/` 的静态预览并自动打开浏览器。

## 目录

```
src/
  data/site.js            教师、课程、资源的人工整理内容
  data/generated.json     预览资源清单（由脚本生成）
  views/                  首页 / 教师主页 / 资源预览页
  components/             导航、页脚、资源卡、PPT 阅读器、二维码画廊
  styles/global.css       设计变量与共享样式
public/
  previews/<teacher>/     课件图片、文档 HTML、二维码
  apps/                   互动应用副本与封面
  files/                  可下载的 DOCX
scripts/
  build_previews.py       生成全部预览资源
  docx2html.py            Word → HTML 转换器
  export_pptx.ps1         调用 WPS 将 PPT 导出为逐页 PNG
```

## 重新生成预览

需要 Windows 环境、已安装 WPS Office，以及 Python 3.11+（`python-docx`、`Pillow`）。

```bash
python scripts/build_previews.py             # 全量重建（会通过 COM 调用 WPS 导出 PPT）
python scripts/build_previews.py --skip-ppt  # 只重建 Word、应用封面与二维码
```

脚本会把课件逐页导出为 1600×900 的 WebP，并生成 420px 缩略图；Word 文档会转换为带独立样式的 HTML 页面，图片写入同级 `assets/`。生成结果与 `src/data/generated.json` 一起提交即可，部署时不需要 WPS。

> 原始课件（95 MB / 303 MB）不纳入 Git，`.gitignore` 已排除。若删除本地原始文件夹，仍可用已提交的 `public/previews/` 正常构建。

## 部署到 GitHub Pages

仓库已包含 `.github/workflows/deploy.yml`：

1. 打开仓库 **Settings → Pages**；
2. 将 **Build and deployment → Source** 设为 **GitHub Actions**；
3. 推送到 `main` 分支，工作流会自动执行 `pnpm build` 并发布 `dist/`。

站点使用 hash 路由和相对资源路径，部署在用户主页根目录或项目子路径下都可以直接访问。

## 版权说明

课件、文档与课堂影像版权归执教教师所有，仅用于教学交流与研讨。
