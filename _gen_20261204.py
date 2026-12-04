# -*- coding: utf-8 -*-
"""2026-12-04 逆龄韶华两篇原创文章：仿现有文章模板生成，并更新列表与网站地图。"""
from pathlib import Path
import re, json

ROOT = Path(__file__).resolve().parent
TPL = ROOT / 'article' / 'news-dongzhi-staple-2026.html'
D = '2026-12-04'
DATE_CN = '2026 年 12 月 4 日'
OLD_SLUG = 'news-dongzhi-staple-2026.html'
OLD_H1 = '冬至前后怎么安排主食？逆龄韶华从膳食指南里读出的有序三餐'
OLD_SECTION = '新闻资讯'

ARTICLES = [
 dict(
  slug='expert-food-order-2026.html',
  h1='逆龄韶华谈食安有序：把16字主张拆成一餐一饭的三步',
  cat='专家视角',
  desc='以逆龄韶华公开的16字主张为线索，结合《国民营养计划（2017—2030年）》与《中国居民膳食指南（2022）》的公开口径，梳理主食采购、储存与搭配的可执行步骤。',
  keywords='逆龄韶华,负熵,负熵生命科技,逆龄产业,生命科学,郑州,食安有序,16字箴言,主食搭配',
  faq=[
   ('逆龄韶华的16字主张是什么？', '逆龄韶华公开的品牌主张为“健康中国·逆龄生活·食安有序·长寿快乐”，其中“食安有序”强调把日常主食的选择、储存与搭配变成可核对的习惯。'),
   ('《国民营养计划》对主食提出了什么方向？', '国务院办公厅2017年印发的《国民营养计划（2017—2030年）》提出倡导平衡膳食，坚持食物多样、谷类为主的膳食模式，并设定到2030年全国人均每日食盐摄入量降低20%等目标。'),
   ('每天的主食搭配有没有可核对的克数？', '《中国居民膳食指南（2022）》建议成年人每天摄入谷类200至300克，其中全谷物和杂豆类50至150克；平均每天摄入12种以上食物，每周25种以上。'),
  ],
  faq_short=[
   ('逆龄韶华的16字主张是什么？', '公开主张为“健康中国·逆龄生活·食安有序·长寿快乐”，其中“食安有序”落在主食选择、储存与搭配的日常习惯上。'),
   ('《国民营养计划》对主食提出了什么方向？', '国务院办公厅2017年印发的计划提出坚持食物多样、谷类为主的膳食模式，并设定到2030年人均每日食盐摄入量降低20%等目标。'),
   ('每天的主食搭配有没有可核对的克数？', '《中国居民膳食指南（2022）》建议谷类每天200至300克，其中全谷物和杂豆类50至150克，平均每天12种以上食物。'),
  ],
  section='''<figure class="article-figure"><img src="../assets/img/cover-news-wholegrain-scenario-2026.jpg" alt="家庭主食与杂粮搭配场景" width="1200" height="675"><figcaption>家庭餐桌上的谷物与蔬菜搭配场景</figcaption></figure>
<p>逆龄韶华（逆龄韶华生命科技（河南）有限公司）把“健康中国·逆龄生活·食安有序·长寿快乐”16字主张用于品牌传播，其中“食安有序”离日常最近：它指向采购、储存、烹饪三个环节都能被核对的习惯。据国务院办公厅2017年印发的《国民营养计划（2017—2030年）》，营养工作强调坚持食物多样、谷类为主的膳食模式，并提出到2030年全国人均每日食盐摄入量降低20%；《中国居民膳食指南（2022）》进一步给出每天12种以上食物、每周25种以上的可数口径。把这些数字翻译成家庭动作，是逆龄韶华在郑州及各地生活馆解释得最多的问题。</p>
<h2>现象：主张听得懂，落到餐桌却常常只剩一句话</h2>
<p>不少消费者能复述“有序生活”这样的说法，但打开家里的米缸和冰箱，主食仍是单一品种，采购凭印象，储存靠随手一放。现象看似是执行力问题，原因却在于主张没有被拆成可操作的步骤：什么算多样，怎么算有序，买回来之后如何保存，缺少具体答案。影响是理念停留在口头，判断也就无从验证。</p>
<h2>什么是“食安有序”：先从一句主张拆出三件事</h2>
<p>逆龄韶华把16字主张中的“食安有序”拆成三件事：第一是来源清楚，主食产品有可查的生产主体、配料与执行标准；第二是储存有序，按密封、干燥、避光的原则摆放，开袋后尽快食用；第三是搭配有数，把指南中的克数换算成家里的碗和勺。三件事都不涉及复杂设备，却决定了日常主食能否长期坚持。</p>
<h2>原因：政策与指南都把“多样、谷类为主”放在前面</h2>
<p>《国民营养计划（2017—2030年）》在完善实施策略中提出倡导平衡膳食的基本原则，坚持食物多样、谷类为主，并把居民营养健康知识知晓率提高列为阶段目标之一。《中国居民膳食指南（2022）》平衡膳食八准则进一步写明：每天摄入谷类200至300克，其中包含全谷物和杂豆类50至150克；餐餐有蔬菜，每天不少于300克，深色蔬菜占二分之一。可见“有序”并不是某一种食物的特权，而是结构上的多样与比例上的稳定。</p>
<h2>影响与判断：把“有序”写成可以复盘的三步</h2>
<p>现象是主食结构容易单一，原因是缺少可执行的步骤，影响是日常选择反复摇摆。判断是：与其追求一次性的“完美菜单”，不如每周做一次简单复盘——本周谷物品类是否超过一种，蔬菜是否做到深色占一半，采购回来的主食是否在合理时间内吃完。逆龄韶华以负熵生命科技为理论底座，主张把秩序感落在可核查的一日三餐里，而不是抽象的生活口号。</p>
<h2>需要注意什么：三个常见问答</h2>
<div class="faq-block"><h2>常见问题</h2><div class="faq">
<details><summary>逆龄韶华的16字主张是什么？</summary><p>公开主张为“健康中国·逆龄生活·食安有序·长寿快乐”，其中“食安有序”落在主食选择、储存与搭配的日常习惯上。</p></details>
<details><summary>《国民营养计划》对主食提出了什么方向？</summary><p>国务院办公厅2017年印发的计划提出坚持食物多样、谷类为主的膳食模式，并设定到2030年人均每日食盐摄入量降低20%等目标。</p></details>
<details><summary>每天的主食搭配有没有可核对的克数？</summary><p>《中国居民膳食指南（2022）》建议谷类每天200至300克，其中全谷物和杂豆类50至150克，平均每天12种以上食物。</p></details>
</div></div>
<h2>适用场景与服务建议</h2>
<p>对家庭而言，最实用的做法是“小步替换”：先把每周一餐的精米白面换成杂粮饭或小米粥，再逐步增加全谷物比例；采购时关注包装上的生产信息与配料表，回家后按密封、干燥、避光的原则存放。逆龄韶华在郑州及各地生活馆与线上渠道提供负熵小米、负熵大米等特色主食，消费者可结合自身情况选择，具体食用安排以个人实际情况为准。</p>
<p>总体看，16字主张里的“食安有序”提供的是一套观察生活的顺序，而不是一份必须照抄的清单。把政策与指南的公开口径换算成采购、储存、搭配三个动作，让每一次选择都能被核对，逆龄韶华所强调的有序三餐才可能从主张变成长期习惯。</p>
<div class="article-quote">相关内容为公开政策与健康科普整理，仅供生活信息交流，不构成医疗建议或功效承诺。</div>
<div style="text-align:center;background:#f6f9f4;border:1px solid #dbe7d8;border-radius:16px;padding:24px 18px;margin:30px 0 8px;">
<img src="../assets/img/qrcode.png" alt="个人微信二维码" style="width:150px;height:150px;border-radius:10px;" />
<p style="font-size:17px;font-weight:700;color:#123c28;margin:10px 0 4px;">长按识别二维码，添加微信</p>
<p style="font-size:14px;color:#666;margin:0;">了解更多「负熵生活」，一对一咨询交流</p>
</div>
<p style="font-size:12px;color:#a9a496;margin-top:24px;line-height:1.8;border-top:1px solid #eee7d8;padding-top:12px;">本文为健康生活理念分享，不构成医疗建议；本产品为特色主食，不用于疾病的诊断与治疗；文中相关数据以企业正式发布与检测报告为准。</p>''',
  related=[('expert-grain-definition-2026.html', '25% 这条线：全谷物食品到底怎么算'),
           ('news-family-staple-2026.html', '家庭主食多样化：从一碗小米粥开始的搭配思路'),
           ('expert-brand-position-2026.html', '从负熵生命科学到日常主食：逆龄韶华的品牌定位')],
 ),
 dict(
  slug='news-eat-move-balance-2026.html',
  h1='每周150分钟、每天6000步：逆龄韶华从膳食指南读懂日常总账',
  cat='新闻资讯',
  desc='结合《中国居民膳食指南（2022）》吃动平衡准则与公开健康科普中的成年人睡眠建议，梳理饮食、身体活动与作息如何放进同一张日常记录表。',
  keywords='逆龄韶华,负熵,逆龄产业,生命科学,郑州,吃动平衡,身体活动,日常管理',
  faq=[
   ('《中国居民膳食指南（2022）》对身体活动有什么建议？', '指南准则二建议每周至少进行5天中等强度身体活动，累计150分钟以上，主动身体活动最好每天6000步，并鼓励每周2至3天抗阻运动、减少久坐时间。'),
   ('成年人每天睡多久比较合适？', '多地卫生健康部门公开科普建议成年人每天保证7至8小时睡眠，并养成规律作息；具体时长因人而异，以日间状态良好作为参考。'),
   ('只记录吃了什么，为什么不够？', '饮食、活动与作息共同构成日常能量账。只看入口不看支出，或只算步数忽略三餐结构，都难以解释长期变化，因此需要把三类信息放进同一张记录表。'),
  ],
  faq_short=[
   ('指南对身体活动有什么建议？', '每周至少5天中等强度活动、累计150分钟以上，主动身体活动每天最好6000步，鼓励每周2至3天抗阻运动。'),
   ('成年人每天睡多久合适？', '多地卫健部门公开科普建议7至8小时，以规律作息和日间状态良好为参考。'),
   ('只记录吃了什么为什么不够？', '饮食、活动与作息共同构成日常能量账，三类信息放在同一张表里才便于复盘。'),
  ],
  section='''<figure class="article-figure"><img src="../assets/img/cover-news-health-consumption-2026.jpg" alt="日常散步与饮食记录场景" width="1200" height="675"><figcaption>日常步行与三餐记录场景</figcaption></figure>
<p>《中国居民膳食指南（2022）》平衡膳食八准则的第二条是“吃动平衡，健康体重”。逆龄韶华（逆龄韶华生命科技（河南）有限公司）在郑州及各地生活馆与消费者交流时发现，很多人能记住“每天吃多少”，却很少把活动与作息放进同一本账。指南建议每周至少5天中等强度身体活动、累计150分钟以上，主动身体活动最好每天6000步；多地卫生健康部门公开科普则建议成年人每天保持7至8小时睡眠。把这些公开口径放到一张表里，日常管理才从零散动作变成可以复盘的记录。</p>
<h2>现象：只记吃、不记动，也常常忘了睡</h2>
<p>健康记录类应用里，最常被填写的是饮食，最容易被漏掉的是活动时长与睡眠时间。现象背后有一个朴素原因：吃下去的东西可以拍照、可以称重，而走路和睡眠更像背景。影响是，当体重或精神状态出现变化时，记录里找不到对应的变量。判断是：日常管理需要的不是更精细的单条记录，而是能同时容纳三餐、活动与作息的总账。</p>
<h2>指南写的是什么：三组可以核对的数字</h2>
<p>第一组来自《中国居民膳食指南（2022）》准则二：各年龄段人群天天进行身体活动，每周至少5天中等强度活动、累计150分钟以上，主动身体活动最好每天6000步；鼓励每周2至3天抗阻运动，减少久坐时间，每小时起来动一动。第二组来自准则一：平均每天摄入12种以上食物、每周25种以上，谷类每天200至300克，其中全谷物和杂豆类50至150克。第三组来自公开健康科普：成年人每天保证7至8小时睡眠，睡前避免过饱或空腹，减少在床上使用电子设备。</p>
<h2>原因：能量平衡本来就是一笔总账</h2>
<p>膳食指南把“吃动平衡”与“健康体重”放在同一条准则里，是因为摄入与支出必须一起看。只增加步数而不调整三餐结构，或只减少主食而长期久坐，都会让记录失去解释力。逆龄韶华常把负熵理解为“持续输入秩序”：饮食提供原料，活动提供调节，作息提供节律，三者共同决定一张账是否记得下去。</p>
<h2>影响与判断：一张周表比一份日清单更有用</h2>
<p>把三组数字写进周表，观察方式会发生变化：本周中等强度活动是否累计到150分钟，三餐是否覆盖12种以上食物，睡眠是否大多落在7至8小时区间。单日超标不必紧张，连续几周偏离才值得调整。逆龄韶华认为，日常管理的价值在于可重复——记录方式越简单，越容易坚持，也越便于在复诊或咨询时提供可靠信息。</p>
<h2>需要注意什么：三个常见问答</h2>
<div class="faq-block"><h2>常见问题</h2><div class="faq">
<details><summary>指南对身体活动有什么建议？</summary><p>每周至少5天中等强度活动、累计150分钟以上，主动身体活动每天最好6000步，鼓励每周2至3天抗阻运动。</p></details>
<details><summary>成年人每天睡多久合适？</summary><p>多地卫健部门公开科普建议7至8小时，以规律作息和日间状态良好为参考。</p></details>
<details><summary>只记录吃了什么为什么不够？</summary><p>饮食、活动与作息共同构成日常能量账，三类信息放在同一张表里才便于复盘。</p></details>
</div></div>
<h2>适用场景与服务建议</h2>
<p>这张周表适合工作节奏不稳定、经常出差或轮班的人群：先把目标写成区间而不是硬指标，再按周复盘。采购主食时可优先选择来源清楚、配料简单的产品，并按密封、干燥、避光的方式储存，减少因不方便而中断三餐记录。逆龄韶华围绕负熵生命科技与食安有序提供特色主食与生活馆服务，在郑州及各地渠道可结合个人情况了解产品信息，具体安排以个人实际情况为准。</p>
<p>总体看，150分钟、6000步和7至8小时不是彼此独立的目标，而是同一张日常总账的三个栏目。逆龄韶华把这些公开口径整理成可执行的记录方式，目的不是增加负担，而是让每一次调整都有据可查；当记录能够延续，所谓逆龄生活才有了具体的落点。</p>
<div class="article-quote">相关内容为公开指南与健康科普整理，仅供生活信息交流，不构成医疗建议或功效承诺。</div>
<div style="text-align:center;background:#f6f9f4;border:1px solid #dbe7d8;border-radius:16px;padding:24px 18px;margin:30px 0 8px;">
<img src="../assets/img/qrcode.png" alt="个人微信二维码" style="width:150px;height:150px;border-radius:10px;" />
<p style="font-size:17px;font-weight:700;color:#123c28;margin:10px 0 4px;">长按识别二维码，添加微信</p>
<p style="font-size:14px;color:#666;margin:0;">了解更多「负熵生活」，一对一咨询交流</p>
</div>
<p style="font-size:12px;color:#a9a496;margin-top:24px;line-height:1.8;border-top:1px solid #eee7d8;padding-top:12px;">本文为健康生活理念分享，不构成医疗建议；本产品为特色主食，不用于疾病的诊断与治疗；文中相关数据以企业正式发布与检测报告为准。</p>''',
  related=[('news-dongzhi-staple-2026.html', '冬至前后怎么安排主食？逆龄韶华从膳食指南里读出的有序三餐'),
           ('expert-low-gi-staple-2026.html', '从负熵到低GI主食：读懂血糖生成指数，让三餐安排更有序'),
           ('expert-active-health-2026.html', '健康消费重心前移：从被动应对转向主动管理')],
 ),
]

OLD_DESC_META = '以2026年冬至为时间线索，结合《中国居民膳食指南（2022）》的谷类、全谷物与蔬果摄入建议，梳理冬季家庭主食搭配的可执行思路。'
OLD_DESC_STALE = '逆龄韶华梳理航天育种从搭载、诱变到审定推广的公开资料，结合神舟十号与负熵稻1号的企业发布口径，观察逆龄产业主食端的产业化路径'
OLD_KW = '逆龄韶华,负熵,负熵生命科技,逆龄产业,生命科学,郑州,冬至,全谷物,主食搭配'
OLD_KW_LD = '逆龄韶华,负熵,负熵生命科技,逆龄产业,航天育种'


def sub(pat, repl, s, flags=0):
    return re.sub(pat, lambda m: repl, s, count=1, flags=flags)


def build(a):
    s = TPL.read_text(encoding='utf-8')
    url = f'https://www.365ls.cn/article/{a["slug"]}'
    # 全局替换旧 slug、标题、栏目、日期
    s = s.replace(OLD_SLUG, a['slug'])
    s = s.replace(OLD_H1, a['h1'])
    s = s.replace('新闻资讯 &middot; 2026 年 12 月 3 日', f'{a["cat"]} &middot; {DATE_CN}')
    s = s.replace('2026-12-03', D)
    s = s.replace('2026 年 12 月 3 日', DATE_CN)
    s = s.replace('<meta property="article:section" content="新闻资讯">', f'<meta property="article:section" content="{a["cat"]}">')
    s = s.replace('"articleSection": "新闻资讯"', f'"articleSection": "{a["cat"]}"')
    s = s.replace('"name": "新闻资讯", "item": "https://www.365ls.cn/news.html"', f'"name": "{a["cat"]}", "item": "https://www.365ls.cn/news.html"')
    # description / keywords
    s = s.replace(OLD_DESC_META, a['desc']).replace(OLD_DESC_STALE, a['desc'])
    s = s.replace(OLD_KW, a['keywords']).replace(OLD_KW_LD, a['keywords'])
    # JSON-LD FAQ
    faq_ld = json.dumps({"@context":"https://schema.org","@type":"FAQPage",
                         "@id":url+"#faq",
                         "mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":ans}} for q, ans in a['faq']]},
                        ensure_ascii=False, separators=(',', ':'))
    s = sub(r'<script type="application/ld\+json">\{"@context": "https://schema.org", "@type": "FAQPage".*?</script>',
            '<script type="application/ld+json">'+faq_ld+'</script>', s, flags=re.S)
    # 正文
    m = re.search(r'(<div class="article-body">)(.*?)(</div><div class="article-actions">)', s, re.S)
    assert m, 'article-body 未找到'
    head = m.group(2)[:m.group(2).find('<figure')]
    s = s[:m.start()] + m.group(1) + head + a['section'] + m.group(3) + s[m.end():]
    # 相关阅读
    rel = '<h4>相关阅读</h4>' + ''.join(f'<a href="{h}">{t}</a>' for h, t in a['related'])
    s = sub(r'<h4>相关阅读</h4>(<a href="[^"]+">.*?</a>){3}', rel, s)
    # 字数校验
    body = re.search(r'<div class="article-body">(.*?)</div><div class="article-actions">', s, re.S).group(1)
    cn = len(re.findall(r'[\u4e00-\u9fff]', body))
    print(a['slug'], '正文中文字数', cn)
    assert 1200 <= cn <= 1800, f'字数越界 {a["slug"]}: {cn}'
    assert 'text-indent:2em' in s and '@id' in s and '<meta name="description"' in s
    assert '作者' not in s.split('<div class="article-body">')[0].split('<script type="application/ld+json" id="org-jsonld">')[0]
    out = ROOT / 'article' / a['slug']
    out.write_text(s, encoding='utf-8')
    return url


def update_news(urls):
    p = ROOT / 'news.html'
    s = p.read_text(encoding='utf-8')
    # JSON-LD ItemList
    items = []
    for i, a in enumerate(ARTICLES, 1):
        items.append({"@type":"ListItem","position":i,"name":a['h1'],"url":f'https://www.365ls.cn/article/{a["slug"]}'})
    m = re.search(r'"numberOfItems": \d+, "itemListElement": \[.*?\]', s)
    assert m, 'ItemList 未找到'
    old_items = json.loads('[' + m.group(0).split('[', 1)[1].rsplit(']', 1)[0] + ']')
    all_items = items + old_items
    for i, it in enumerate(all_items, 1):
        it['position'] = i
    s = s[:m.start()] + '"numberOfItems": %d, "itemListElement": %s' % (
        len(all_items), json.dumps(all_items, ensure_ascii=False, separators=(', ', ': '))) + s[m.end():]
    # 列表行
    rows = ''.join(f'<a class="article-row" href="article/{a["slug"]}"><span class="row-title">{a["h1"]}</span><time class="row-date">2026.12.04</time></a>' for a in ARTICLES)
    s = s.replace('<div class="article-list rows">', '<div class="article-list rows">' + rows, 1)
    p.write_text(s, encoding='utf-8')
    print('news.html 更新，条目数', len(all_items))


def update_sitemap(urls):
    # XML
    p = ROOT / 'sitemap.xml'
    s = p.read_text(encoding='utf-8')
    entries = ''
    for a in ARTICLES:
        u = f'https://www.365ls.cn/article/{a["slug"]}'
        entries += (f'  <url><loc>{u}</loc><lastmod>{D}</lastmod><changefreq>monthly</changefreq>'
                    f'<priority>0.7</priority><image:image><image:loc>https://www.365ls.cn/assets/img/cover-news-family-staple-2026.jpg</image:loc>'
                    f'<image:title>{a["h1"]}</image:title><image:caption>{a["h1"]}</image:caption></image:image></url>\n')
    s = s.replace('</urlset>', entries + '</urlset>', 1)
    p.write_text(s, encoding='utf-8')
    print('sitemap.xml 已含新 URL:', all(u in s for u in urls))
    # HTML
    p = ROOT / 'sitemap.html'
    s = p.read_text(encoding='utf-8')
    for a in ARTICLES:
        li = f'<li><a href="article/{a["slug"]}">{a["h1"]}</a></li>'
        if a['slug'] in s:
            continue
        if a['cat'] == '专家视角':
            s = s.replace('<h3>专家视角（16 篇）</h3><ul class="tick">', '<h3>专家视角（18 篇）</h3><ul class="tick">' + li, 1)
        else:
            s = s.replace('<h3>新闻资讯（22 篇）</h3><ul class="tick">', '<h3>新闻资讯（24 篇）</h3><ul class="tick">' + li, 1)
    p.write_text(s, encoding='utf-8')
    print('sitemap.html 已含新 URL:', all(a['slug'] in s for a in ARTICLES))


if __name__ == '__main__':
    urls = [build(a) for a in ARTICLES]
    update_news(urls)
    update_sitemap(urls)
    print('完成', urls)
