import media from './generated.json'

export const BASE = import.meta.env.BASE_URL || '/'

export function asset(path) {
  if (!path) return ''
  if (/^(https?:)?\/\//.test(path) || path.startsWith('data:')) return path
  return `${BASE.replace(/\/$/, '')}/${String(path).replace(/^\//, '')}`
}

export function formatSize(bytes) {
  if (!bytes) return ''
  if (bytes < 1024) return `${bytes} B`
  if (bytes < 1024 * 1024) return `${Math.round(bytes / 1024)} KB`
  return `${(bytes / 1024 / 1024).toFixed(1)} MB`
}

const QR_LABELS = {
  yang: {
    'trial-1': '第一轮试教',
    'trial-2': '第二轮试教',
  },
  liu: {
    'trial-1': '第一轮试教',
    'trial-2': '第二轮试教',
    promotion: '推广课',
  },
}

function slidesResource(teacher, extra) {
  const ppt = media[teacher].ppt
  return {
    id: `${teacher}-ppt`,
    teacher,
    kind: 'slides',
    group: 'courseware',
    typeLabel: '教学课件',
    badge: 'PPT',
    meta: `${ppt.count} 页 · 网页版`,
    cover: ppt.cover,
    slides: ppt.slides,
    thumbs: ppt.thumbs,
    count: ppt.count,
    tags: ['课件', `${ppt.count} 页`],
    ...extra,
  }
}

function docResource(teacher, slug, extra) {
  const doc = media[teacher].docs[slug]
  return {
    id: `${teacher}-${slug}`,
    teacher,
    kind: 'doc',
    group: 'docs',
    typeLabel: '过程文档',
    badge: 'DOCX',
    meta: `DOCX · ${formatSize(doc.size)}`,
    preview: doc.preview,
    tags: ['Word', '仅在线预览'],
    ...extra,
  }
}

function appResource(teacher, slug, extra) {
  const app = media[teacher].apps.items[slug]
  const covers = media[teacher].apps.covers || {}
  return {
    id: `${teacher}-${slug}`,
    teacher,
    kind: 'app',
    group: 'interactive',
    typeLabel: '互动应用',
    badge: 'HTML',
    meta: 'HTML · 可交互',
    preview: app.preview,
    cover: covers[slug] || '',
    tags: ['互动', '需联网'],
    ...extra,
  }
}

function reportResource(slug, extra) {
  const doc = media.reports.docs[slug]
  return {
    id: `report-${slug}`,
    teacher: 'reports',
    kind: 'doc',
    group: 'reports',
    typeLabel: '调研报告',
    badge: 'DOCX',
    meta: `DOCX · ${formatSize(doc.size)}`,
    preview: doc.preview,
    tags: ['调研资料', '仅在线预览'],
    ...extra,
  }
}

function galleryResource(teacher, extra) {
  const images = media[teacher].qr.map((item) => ({
    ...item,
    label: QR_LABELS[teacher][item.slug] || '美篇记录',
  }))
  return {
    id: `${teacher}-qr`,
    teacher,
    kind: 'gallery',
    group: 'extras',
    typeLabel: '美篇二维码',
    badge: 'QR',
    meta: `${images.length} 张 · 扫码查看`,
    cover: images[0].src,
    images,
    tags: ['美篇', '课堂记录'],
    ...extra,
  }
}

const YANG_RESOURCES = [
  slidesResource('yang', {
    title: '慧眼辨真假 理性用AI · 教学课件',
    desc: '32 页完整课件：从「司马光砸缸」AI 错图，到四类 AI 问题、核验三步法与安全用网。',
  }),
  docResource('yang', 'design', {
    title: '教学设计',
    desc: '完整教案：教材分析、学情分析、教学目标、重难点与五阶教学过程。',
  }),
  docResource('yang', 'task', {
    title: '学习任务单',
    desc: '三关闯关任务单，配套图像找茬、诗词查证与竖式计算记录。',
  }),
  docResource('yang', 'reflection', {
    title: '教学反思',
    desc: '三次乡镇课堂实践后的复盘：教学亮点、存在问题与四条改进策略。',
  }),
  docResource('yang', 'discussion', {
    title: '研讨记录表',
    desc: '课题研究课研讨记录，含课堂照片、同伴建议与修改意见。',
  }),
  docResource('yang', 'homework', {
    title: '作业练习',
    desc: '分层课后实践：向家人演示 AI 会犯错，并记录一次完整的核验过程。',
  }),
  appResource('yang', 'health', {
    title: 'AI 体检小助手',
    desc: 'AI 小助手「体检中心」：在对话与闯关中练习核验 AI 的回答。',
  }),
  appResource('yang', 'lab', {
    title: '真相验证实验室',
    desc: '8 份可疑档案，用百科、教材与逻辑推理，为每条信息盖上「谣言」或「真相」的印章。',
  }),
  galleryResource('yang', {
    title: '研究课美篇二维码',
    desc: '两轮研究课的美篇记录。扫码查看课堂现场、学生作品与研讨过程。',
  }),
]

const LIU_RESOURCES = [
  slidesResource('liu', {
    title: '摘掉AI的「有色眼镜」· 教学课件',
    desc: '35 页完整课件：AI 招聘会、文生图观察、Python 对比实验与思辨追问。',
  }),
  docResource('liu', 'design', {
    title: '教学设计',
    desc: '九年级 AI 通识课教案：从算法偏见到数据公平的完整五阶设计。',
  }),
  docResource('liu', 'worksheet', {
    title: '学习单',
    desc: '导学案、随堂测试与课堂评价表，配套实验插图与记录栏。',
  }),
  docResource('liu', 'reflection', {
    title: '教学反思',
    desc: '从「看见偏见」到「验证偏见」：课堂亮点、不足与后续改进设想。',
  }),
  docResource('liu', 'discussion', {
    title: '研讨记录表',
    desc: '课题研究课研讨记录，含研讨照片、课堂观察与调整意见。',
  }),
  docResource('liu', 'case', {
    title: '教学案例',
    desc: '生成式 AI 伦理教学应用案例，完整呈现设计背景、实施路径与反思。',
  }),
  appResource('liu', 'eval-teacher', {
    title: 'AI 算法偏见 · 课堂评价表（教师看板）',
    desc: '汇总学生自评与互评，查看各小组在偏见认知、成因理解、课堂参与与 AI 向善等维度的表现。',
  }),
  appResource('liu', 'eval-student', {
    title: 'AI 算法偏见 · 课堂评价表（学生答题页）',
    desc: '学生随堂完成 AI 算法偏见自评，提交结果汇入教师课堂评价看板。',
  }),
  appResource('liu', 'scoreboard', {
    title: 'AI 算法偏见 · 小组积分表',
    desc: '记录课堂任务与答题积分，支持小组间实时对比，作为课堂激励与过程性评价工具。',
  }),
  {
    id: 'liu-video',
    teacher: 'liu',
    kind: 'video',
    group: 'video',
    typeLabel: '课堂实录',
    badge: 'B站',
    meta: '40:16 · Bilibili',
    title: '《摘掉AI的「有色眼镜」》课堂实录',
    desc: '完整课堂实录（40 分 16 秒），视频托管于 Bilibili，可在线播放、切换清晰度与全屏观看。',
    cover: 'previews/liu/video/cover.webp',
    embed: 'https://player.bilibili.com/player.html?isOutside=true&aid=117738425031036&bvid=BV1THCuzwE6H&cid=44220679778&p=1&high_quality=1&danmaku=0',
    external: 'https://www.bilibili.com/video/BV1THCuzwE6H/',
    tags: ['课堂实录', 'Bilibili'],
  },
  galleryResource('liu', {
    title: '美篇二维码',
    desc: '第一轮、第二轮试教与推广课的美篇记录，扫码回看课堂现场。',
  }),
]

const REPORT_RESOURCES = [
  reportResource('survey', {
    title: '初中生生成式 AI 伦理素养现状调查',
    desc: '基于 416 份有效问卷，从认知程度、使用行为、伦理认知与学校教育四个维度，呈现「基础认知达标、深度认知不足」的现状。',
    tags: ['问卷分析', '416 份'],
  }),
  reportResource('literature', {
    title: '生成式 AI 伦理素养培育研究（文献综述）',
    desc: '围绕政策与素养框架、内涵与实施路径、课程融入与实践三条线索，梳理研究缺口，明确课题的实践定位。',
    tags: ['文献综述', '研究框架'],
  }),
]

function makeStats(teacher, resources) {
  const ppt = media[teacher].ppt
  const docs = resources.filter((r) => r.kind === 'doc').length
  const apps = resources.filter((r) => r.kind === 'app').length
  const qr = resources.find((r) => r.kind === 'gallery')?.images.length || 0
  return [
    { value: ppt.count, unit: '页', label: '教学课件' },
    { value: docs, unit: '份', label: '过程文档' },
    { value: apps, unit: '个', label: '互动应用' },
    { value: qr, unit: '张', label: '课堂记录' },
  ]
}

export const teachers = [
  {
    slug: 'yang',
    index: '01',
    name: '杨来颜',
    english: 'YANG LAIYAN',
    school: '定安县仙沟思源实验学校',
    subject: '信息科技',
    grade: '四年级',
    role: '执教教师',
    caseLabel: '课例一',
    researchFocus: 'AI 幻觉 · 信息核验',
    researchQuestion: '生成式 AI 的「幻觉」，能否被四年级学生看见、验证并解释？',
    researchNote:
      '课例一把生成式 AI 的事实性错误拆成图像、文本、计算三类可观察证据：学生先找茬，再查证，最后动手验算，完整经历「先质疑、再核验、后使用」的判断过程，让抽象的 AI 伦理变成可操作、可讨论的课堂经验。',
    accent: '#A9711F',
    accentInk: '#6E4410',
    soft: '#F6E9D4',
    wash: '#FBF4E7',
    quote: 'AI 工具可以用，但不能全信。凡事要独立思考、多方验证。',
    quoteSource: '教学反思',
    intro:
      '定安县仙沟思源实验学校信息科技教师。她把 AI 素养课带进乡镇课堂，用游戏化闯关和跨学科案例，陪孩子建立「先质疑、再核验、后使用」的习惯。',
    focus: ['四年级', '信息科技', 'AI 幻觉', '信息核验'],
    course: {
      title: '慧眼辨真假 理性用AI',
      short: '慧眼辨真假',
      subtitle: '人教版信息科技 · 四年级第 30 课',
      description:
        '以「AI 安全领航员」闯关为主线，把生成式 AI 的望文生义、答非所问、张冠李戴、计算错误四类问题，转化为找茬、查证、验算三关任务。',
      questions: [
        'AI 生成的「司马光砸缸」插画，哪里不对？',
        'AI 写的苏轼诗词，真的存在吗？',
        '359×26，AI 算对了吗？',
      ],
      stages: [
        { name: '实景导学', note: 'AI 动画还原课堂冲突' },
        { name: '理论渗透', note: '四类 AI 错误与概率生成' },
        { name: '场景实践', note: '图像找茬 · 诗词查证 · 竖式验算' },
        { name: '思辨提升', note: '隐私、虚假信息与法规' },
        { name: '分层综评', note: '领航员证书 + 分层作业' },
      ],
      highlights: [
        {
          title: '闯关，而不是听讲',
          text: 'AI 纠错小侦探、AI 真相核查官、AI 安全小舵手，三关把知识点变成任务，也把课堂评价变成通关。',
        },
        {
          title: '用语文和数学给 AI 找错',
          text: '司马光砸缸的错图、不存在的苏轼诗、359×26 的错误竖式，都是学生亲手找到的证据。',
        },
        {
          title: '把证书带回家',
          text: '通关颁发「AI 安全领航员」证书；必做与选做作业，让家人也听一次「AI 也会犯错」。',
        },
      ],
      overview: [
        '这是一节面向乡镇四年级学生的信息科技课。学生日常接触过豆包、元宝等 AI 工具，却容易把 AI 当作「什么都懂的万能工具」。本课以「AI 安全领航员」闯关为主线，把生成式 AI 的四类典型问题拆成可观察、可验证的任务。',
        '课堂不急着讲原理，而是先让学生在看图、查诗、验算中亲历「AI 也会错」；再回到「为什么会错」，最后讨论隐私、虚假信息与安全用网的边界。',
      ],
    },
    stats: makeStats('yang', YANG_RESOURCES),
    resources: YANG_RESOURCES,
    cover: media.yang.ppt.cover,
    cardCover: media.yang.ppt.slides[0],
    pptCount: media.yang.ppt.count,
  },
  {
    slug: 'liu',
    index: '02',
    name: '刘芳',
    english: 'LIU FANG',
    school: '海南华侨中学附属定安中学',
    subject: '人工智能通识',
    grade: '九年级',
    role: '执教教师',
    caseLabel: '课例二',
    researchFocus: '算法偏见 · 数据公平',
    researchQuestion: '抽象的「算法偏见」，如何变成学生可观察、可验证的课堂经验？',
    researchNote:
      '课例二用文生图呈现偏见、用 Python 对比实验验证偏见、用 AI 互动问答解释偏见。学生从「同一段代码、只改训练数据，结果却变了」的证据出发，把偏见从技术问题还原为数据与人的选择。',
    accent: '#2F6153',
    accentInk: '#1D4037',
    soft: '#E4EFE7',
    wash: '#F0F6F1',
    quote: '学生不仅要「会用 AI」，更要「看懂 AI」。',
    quoteSource: '教学反思',
    intro:
      '海南华侨中学附属定安中学教师。她关注 AI 伦理与算法公平，把抽象的「偏见」变成学生看得见、跑得动、辩得清的课堂实验。',
    focus: ['九年级', '人工智能通识', '算法偏见', 'AI 伦理'],
    course: {
      title: '摘掉AI的「有色眼镜」',
      short: '摘掉AI的「有色眼镜」',
      subtitle: '九年级 · AI 社会创新单元第 1 课时',
      description:
        '以「AI 招聘会」为情境，先用文生图让算法偏见「被看见」，再用 Python 对比实验让偏见「被验证」，最后借 AI 互动问答追问偏见的根源。',
      questions: [
        '为什么 AI 画的程序员，总是相似的模样？',
        '只改训练数据，AI 的招聘评分为什么会变？',
        '算法偏见，是 AI 自己的偏见吗？',
      ],
      stages: [
        { name: '实景导学', note: 'AI 招聘会与文生图观察' },
        { name: '理论渗透', note: '算法偏见：表现、成因、规避' },
        { name: '场景实践', note: 'Python 模拟招聘对比实验' },
        { name: '思辨提升', note: 'AI 追问：偏见从何而来' },
        { name: '分层综评', note: '思维导图 + 自我诊断 + 随堂测试' },
      ],
      highlights: [
        {
          title: '让偏见被看见',
          text: '同一句提示词生成 5 张「正在工作的程序员」，学生先观察人物特征，再为这种不公正命名。',
        },
        {
          title: '让因果可验证',
          text: '两套训练数据、同一段代码，男女评分从「8.51 对 3.26」开始变化——证据由学生自己跑出来。',
        },
        {
          title: '让思辨有支点',
          text: '向 AI 追问偏见的根源，再用实验数据判断：偏见不在机器，而在人与数据的选择。',
        },
      ],
      overview: [
        '这是一节面向九年级学生的人工智能通识课。学生已经用过 AI，对输出偏差有感性感受，但尚未建立「算法偏见」的理性认知。本课以「AI 招聘会」为情境，沿着「发现偏见—解释偏见—削弱偏见—反思偏见」展开。',
        '文生图让偏见被看见，Python 对比实验让偏见被验证，AI 互动问答让偏见被追问。学生最终要回答的不是「AI 有没有偏见」，而是「偏见从哪里来，我们能做什么」。',
      ],
    },
    stats: makeStats('liu', LIU_RESOURCES),
    resources: LIU_RESOURCES,
    cover: media.liu.ppt.cover,
    cardCover: media.liu.ppt.slides[2],
    pptCount: media.liu.ppt.count,
  },
]

export const allResources = [...teachers.flatMap((t) => t.resources), ...REPORT_RESOURCES]

export const reports = REPORT_RESOURCES

export function findTeacher(slug) {
  return teachers.find((t) => t.slug === slug)
}

export function findResource(id) {
  return allResources.find((r) => r.id === id)
}

const interactionCount = teachers.reduce(
  (total, teacher) =>
    total +
    teacher.resources.filter((resource) => resource.kind === 'app').length +
    (teacher.resources.find((resource) => resource.kind === 'gallery')?.images.length || 0),
  0,
)

export const siteStats = [
  { value: '2', label: '个研究课例' },
  { value: String(teachers.reduce((sum, t) => sum + t.pptCount, 0)), label: '页教学课件' },
  { value: String(teachers.reduce((sum, t) => sum + t.resources.filter((r) => r.kind === 'doc').length, 0)), label: '份过程文档' },
  { value: String(interactionCount), label: '个互动与记录' },
]

export const resourceGroups = [
  { key: 'all', label: '全部资源' },
  { key: 'courseware', label: '教学课件' },
  { key: 'docs', label: '过程文档' },
  { key: 'interactive', label: '互动应用' },
  { key: 'video', label: '课堂实录' },
  { key: 'extras', label: '课堂记录' },
]
