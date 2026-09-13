"""Generate dependency-free static pages: python3 scripts/build.py."""
import json
from pathlib import Path
from html import escape
ROOT = Path(__file__).resolve().parents[1]
projects = json.loads((ROOT / 'data/projects.json').read_text())

def art(kind):
    if kind == 'graph':
        return '<svg viewBox="0 0 400 200" aria-hidden="true"><g stroke="currentColor" stroke-width="1.5" opacity=".45"><path d="M60 120 130 45 215 95 310 40 345 135 260 170 215 95 130 160 60 120 215 95M130 45 130 160 260 170 345 135M310 40 260 170" fill="none"/></g><g fill="currentColor">'+''.join(f'<circle cx="{x}" cy="{y}" r="{r}"/>' for x,y,r in [(60,120,7),(130,45,10),(215,95,14),(310,40,6),(345,135,9),(260,170,7),(130,160,6)])+'</g></svg>'
    if kind == 'chart':
        return '<svg viewBox="0 0 400 200" aria-hidden="true"><g stroke="currentColor" opacity=".15"><path d="M40 40H365M40 80H365M40 120H365M40 160H365M80 30V170M160 30V170M240 30V170M320 30V170"/></g><path d="m40 150 35-14 30 9 35-50 35 14 30-42 35 17 35-37 30 15 55-35" stroke="currentColor" stroke-width="3" fill="none"/><circle cx="360" cy="27" r="5" fill="currentColor"/></svg>'
    return '<div class="art-type" aria-hidden="true">'+{'math':'2⁶⁴ + 1','blocks':'▟ ▚ ▙','game':'↗ · ↘','grid':'＋ × ＋','snake':'┏━━┛','web':'&lt;/&gt;'}[kind]+'</div>'

def card(p,i):
    return f'''<a class="project-card" data-category="{p['category']}" href="https://github.com/shawnxyb/{p['name']}">
      <div class="project-art {p['visual']}"><span class="art-index">EXPLORATION / {i+1:02}</span>{art(p['visual'])}<span class="art-arrow" aria-hidden="true">↗</span></div>
      <div class="card-body"><p class="eyebrow">{p['label']}</p><h3>{p['title']}</h3><p class="repo-name">{p['name']}</p><p class="description">{p['description']}</p><div class="tags">{''.join('<span>'+escape(t)+'</span>' for t in p['tags'])}</div></div></a>'''

def page(is_projects=False):
    title = '项目陈列室' if is_projects else '代码、实验与好奇心'
    path = 'projects/' if is_projects else ''
    nav = ''.join(f'<a href="{url}"'+(' aria-current="page"' if active else '')+f'>{label}</a>' for url,label,active in [('/', '首页',not is_projects),('/projects/','项目',is_projects),('/#about','关于',False)])
    head = f'''<!DOCTYPE html><html lang="zh-CN"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{title} — shawnxyb</title><meta name="description" content="shawnxyb 的个人作品集：图学习与链路预测、算法工程、数学建模和游戏实践。记录从想法到代码、从实验到理解的过程。"><meta name="color-scheme" content="light dark"><meta property="og:title" content="{title} — shawnxyb"><meta property="og:description" content="代码、实验与好奇心。探索我的项目与学习记录。"><meta property="og:type" content="website"><meta property="og:url" content="https://shawnxyb.github.io/{path}"><link rel="canonical" href="https://shawnxyb.github.io/{path}"><link rel="icon" href="/favicon.svg" type="image/svg+xml"><script src="/js/theme.js"></script><link rel="stylesheet" href="/css/style.css"><script src="/js/main.js" defer></script></head><body><a class="skip-link" href="#content">跳到内容</a><header class="site-header"><nav class="container" aria-label="主导航"><a href="/" class="brand"><span class="brand-mark">s.</span>shawnxyb<span class="brand-dot">/</span></a><div class="nav-links">{nav}</div><button id="themeToggle" class="theme-toggle" aria-label="切换主题" hidden>◐</button></nav></header><main id="content">'''
    if is_projects:
        hero = '''<section class="container page-intro"><p class="eyebrow">THE PROJECT INDEX / 项目索引</p><h1>想法的，<em>落点。</em></h1><p class="intro">从一段算法到一次实验，每一个项目都是理解世界的一种方式。</p></section>'''
        controls = '''<div class="project-tools" hidden><div class="filters" role="group" aria-label="项目分类"><button data-filter="all" aria-pressed="true">全部</button><button data-filter="research" aria-pressed="false">研究与实验</button><button data-filter="engineering" aria-pressed="false">算法与工程</button><button data-filter="games" aria-pressed="false">游戏实践</button></div><label class="search"><span class="sr-only">搜索项目</span><input type="search" placeholder="搜索项目或技术…" id="projectSearch"></label></div><p id="resultCount" class="result-count" aria-live="polite" hidden></p>'''
    else:
        hero = '''<section class="container hero"><div class="hero-copy"><p class="eyebrow"><span class="live-dot"></span> HELLO, WORLD. / 你好，世界</p><h1>保持好奇，<br>让想法<em>发生。</em></h1><p class="intro">我是 <strong>shawnxyb</strong>。在代码与实验之间探索，<br class="desktop-break">把每一次学习，变成可以运行、可以分享的作品。</p><div class="hero-actions"><a class="button primary" href="/projects/">探索我的项目 <span aria-hidden="true">↗</span></a><a class="text-link" href="https://github.com/shawnxyb">GitHub <span aria-hidden="true">↗</span></a></div><p class="hero-caption">LEARN. BUILD. UNDERSTAND. REPEAT.</p></div><div class="hero-art" aria-hidden="true"><div class="orbit orbit-one"></div><div class="orbit orbit-two"></div><div class="orbit orbit-three"></div><span class="orbit-point point-one"></span><span class="orbit-point point-two"></span><div class="core">s<span>.</span></div><span class="art-note note-top">ideas → experiments</span><span class="art-note note-bottom">curiosity is the starting point_</span><span class="coordinate">01 / EXPLORING</span></div></section><div class="container topic-strip"><span>EXPLORING</span><p>图学习与链路预测</p><b>＋</b><p>算法与数据结构</p><b>＋</b><p>数学建模</p><b>＋</b><p>交互与游戏</p></div>'''
        controls = '<div class="section-heading"><div><p class="eyebrow">SELECTED WORK / 精选项目</p><h2>在实践中，寻找答案。</h2></div><a class="text-link" href="/projects/">全部项目 <span aria-hidden="true">↗</span></a></div>'
    content = '<section class="container work-section" aria-label="项目展示">'+controls+'<div class="project-grid">'+''.join(card(p,i) for i,p in enumerate(projects if is_projects else projects[:3]))+'</div><p id="emptyState" class="empty-state" hidden>没有找到匹配的项目，试试其他关键词或分类。</p></section>'
    about = '' if is_projects else '''<section class="container about" id="about"><div><p class="eyebrow">A LITTLE ABOUT ME / 关于我</p><h2>不止写出代码，<br>也想弄懂为什么。</h2></div><div class="about-copy"><p>从数据结构与 C/C++ 游戏，到图学习和数学建模，我喜欢把抽象的知识变成具体的作品，再用实验检验自己的理解。</p><p>这里是我的数字工作台：收集项目，整理探索，也留下持续学习的痕迹。</p><a class="text-link" href="https://github.com/shawnxyb">在 GitHub 看更多探索 ↗</a></div></section>'''
    return head+hero+content+about+'''</main><footer class="container"><a class="brand" href="/">shawnxyb<span class="brand-dot">.</span></a><p>Built with curiosity &amp; code.</p><a href="https://github.com/shawnxyb">GitHub ↗</a></footer></body></html>'''

(ROOT/'index.html').write_text(page(), encoding='utf-8')
(ROOT/'projects/index.html').write_text(page(True), encoding='utf-8')
