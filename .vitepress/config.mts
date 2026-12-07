import { defineConfig } from 'vitepress'
import mathjax3 from 'markdown-it-mathjax3'

export default defineConfig({
  title: 'AI Delivery Handbook',
  titleTemplate: ':title · AI Delivery Handbook',
  description: 'The engineering half of AI — retrieval, multimodal generation, orchestration, guardrails, evaluation. Every chapter ships with a runnable lab.',

  lang: 'zh-CN',
  srcDir: './docs',
  // GitHub Pages 不支持无扩展名路由，cleanUrls 保持关闭

  // GitHub Pages 项目站需要这一行；若绑自定义域名，改成 '/'
  base: '/ai-delivery-handbook/',

  head: [
    ['meta', { name: 'keywords', content: 'AI, LLM, RAG, video generation, AI agents, guardrails, evaluation, handbook' }]
  ],

  themeConfig: {
    nav: [
      { text: '六卷', link: '/00-map/index.md' },
      { text: '归位', link: '/00-map/index.md' },
      { text: '理解', link: '/01-understand/index.md' },
      { text: '生成', link: '/02-generate/index.md' },
      { text: '编排', link: '/03-orchestrate/index.md' },
      { text: '约束', link: '/04-constrain/index.md' },
      { text: '验收', link: '/05-verify/index.md' }
    ],

    sidebar: {
      '/00-map/': [
        {
          text: '卷 0 · 归位',
          items: [
            { text: '卷首：这卷解决什么', link: '/00-map/index.md' },
            { text: '01 为什么提法这么乱', link: '/00-map/01-why-confusing' },
            { text: '02 坐标系：三问定位置', link: '/00-map/02-coordinates' },
            { text: '03 选型判据', link: '/00-map/03-selection' }
          ]
        }
      ],
      '/01-understand/': [
        {
          text: '卷 1 · 理解',
          items: [
            { text: '卷首：这卷解决什么', link: '/01-understand/index.md' },
            { text: '04 向量索引：HNSW 的参数与失效边界', link: '/01-understand/04-vector-index' }
          ]
        }
      ],
      '/02-generate/': [
        {
          text: '卷 2 · 生成',
          items: [{ text: '卷首：五模态结构', link: '/02-generate/index.md' }]
        }
      ],
      '/03-orchestrate/': [
        {
          text: '卷 3 · 编排',
          items: [{ text: '卷首：待写', link: '/03-orchestrate/index.md' }]
        }
      ],
      '/04-constrain/': [
        {
          text: '卷 4 · 约束',
          items: [{ text: '卷首：待写', link: '/04-constrain/index.md' }]
        }
      ],
      '/05-verify/': [
        {
          text: '卷 5 · 验收',
          items: [{ text: '卷首：待写', link: '/05-verify/index.md' }]
        }
      ]
    },

    socialLinks: [
      { icon: 'github', link: 'https://github.com/f80310020-ai/ai-delivery-handbook' }
    ],

    outline: { level: [2, 3], label: '本页目录' },

    search: { provider: 'local' },

    docFooter: { prev: '上一节', next: '下一节' },

    footer: {
      message: '正文 CC BY-NC-SA 4.0 · 代码 Apache-2.0',
      copyright: 'AI Delivery Handbook'
    }
  },

  markdown: {
    config: (md) => {
      md.use(mathjax3)
    }
  }
})
