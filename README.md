# 明辨 · 生成式 AI 伦理素养培育实践研究

**中小学信息科技教学中生成式AI伦理素养培育实践研究** 的课题展示站，使用 **Vue 3 + Vite** 构建。网站以两节研究课例为支点，呈现研究背景、研究问题、课堂设计、过程性资料与阶段成果；课件、文档、互动工具、调研报告与课堂实录均可直接在浏览器中预览；课堂实录通过 Bilibili 播放器嵌入，不在站内加载本地视频文件。

![首页](docs/screens/home.png)

![研究概况](docs/screens/research.png)

![调研报告](docs/screens/reports.png)

![课堂实录](docs/screens/video.png)

## 内容

- **首页**：课题主张、两个研究课例、研究路径、研究者的声音、课题档案
- **研究概况**（`/research`）
  - 研究背景与核心概念：辨识力、解释力、行动力
  - 三个研究问题与研究设计循环
  - 两节研究课例、调研报告与阶段成果
- **调研报告**（`/reports`）
  - 初中生生成式 AI 伦理素养现状调查（416 份有效问卷）
  - 生成式 AI 伦理素养培育研究文献综述
- **研究课例**（2 个课例 / 2 位执教教师）
  - 课例一：杨来颜 · 定安县仙沟思源实验学校 · 四年级《慧眼辨真假 理性用AI》
  - 课例二：刘芳 · 海南华侨中学附属定安中学 · 九年级《摘掉AI的「有色眼镜」》
- **20 项课例资源 + 2 份调研报告**
  - 67 页教学课件（32 + 35），带缩略图、键盘切换与全屏
  - 10 份过程性文档，保留表格、图片、字号层级，仅支持网页在线阅读（不提供 DOCX 下载）
  - 5 个互动 HTML 应用：AI 体检小助手、真相验证实验室、AI 算法偏见课堂评价表（教师看板 / 学生答题页）、小组积分表
  - 1 段课堂实录：刘芳《摘掉AI的「有色眼镜」》，通过 [Bilibili 播放器](https://www.bilibili.com/video/BV1THCuzwE6H/)在线观看
  - 5 张课堂记录二维码，支持放大与切换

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
  data/site.js            教师、课例、资源的人工整理内容
  data/research.js        课题背景、概念、研究问题、研究设计、成果
  data/generated.json     预览资源清单（由脚本生成）
  views/                  首页 / 研究概况 / 调研报告 / 课例主页 / 资源预览页
  components/             导航、页脚、资源卡、PPT 阅读器、二维码画廊
  styles/global.css       设计变量与共享样式
public/
  previews/<teacher>/     课件图片、课例文档 HTML、二维码
  previews/reports/       调研报告 HTML 与图表
  apps/                   互动应用副本与封面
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

## 版权与说明

本页呈现的是课题阶段性实践与过程性资料，不作为量化研究结论。课件、文档与课堂影像版权归执教教师所有，仅用于教学交流与研讨；所有文档仅提供在线预览，不提供原文件下载。
