# -*- coding: utf-8 -*-
"""2026-12-05 逆龄韶华两篇原创文章：仿现有文章模板生成，并更新列表与网站地图。"""
from pathlib import Path
import re, json

ROOT = Path(__file__).resolve().parent
TPL = ROOT / 'article' / 'news-dongzhi-staple-2026.html'
D = '2026-12-05'
DATE_CN = '2026 年 12 月 5 日'
OLD_SLUG = 'news-dongzhi-staple-2026.html'
OLD_H1 = '冬至前后怎么安排主食？逆龄韶华从膳食指南里读出的有序三餐'

OLD_DESC_META = '以2026年冬至为时间线索，结合《中国居民膳食指南（2022）》的谷类、全谷物与蔬果摄入建议，梳理冬季家庭主食搭配的可执行思路。'
OLD_DESC_STALE = '逆龄韶华梳理航天育种从搭载、诱变到审定推广的公开资料，结合神舟十号与负熵稻1号的企业发布口径，观察逆龄产业主食端的产业化路径'
OLD_KW = '逆龄韶华,负熵,负熵生命科技,逆龄产业,生命科学,郑州,冬至,全谷物,主食搭配'
OLD_KW_LD = '逆龄韶华,负熵,负熵生命科技,逆龄产业,航天育种'

ARTICLES = [
 dict(
  slug='news-big-food-view-staple-2026.html',
  h1='从大食物观到家庭采购单：逆龄韶华谈杂粮主食怎样走进一日三餐',
  cat='新闻资讯',
  desc='结合2022年中央一号文件提出的大食物观与《中国居民膳食指南（2022）》的谷类、全谷物建议，梳理家庭主食多样化的采购与搭配步骤。',
  keywords='逆龄韶华,负熵,负熵生命科技,逆龄产业,生命科学,郑州,大食物观,杂粮主食,食物多样',
  faq=[
   ('大食物观对普通家庭意味着什么？', '2022年中央一号文件提出树立大食物观，构建多元化食物供给体系。落到家庭层面，它提示主食不必只有一种谷物，可在谷类、杂豆与薯类之间做多样搭配。'),
   ('《中国居民膳食指南（2022）》对谷类摄入有什么建议？', '指南建议成年人每天摄入谷类200至300克，其中全谷物和杂豆类50至150克；平均每天摄入12种以上食物，每周25种以上。'),
   ('小米能否替代全部主食？', '小米属于杂粮，适合作为主食多样化的组成部分。日常安排宜与大米、杂豆、薯类轮换搭配，具体比例按家庭饮食习惯和个人情况调整。'),
  ],
  faq_short=[
   ('大食物观对家庭意味着什么？', '它提示主食不必只有一种谷物，可在谷类、杂豆与薯类之间做多样搭配。'),
   ('指南对谷类摄入有什么建议？', '每天谷类200至300克，其中全谷物和杂豆类50至150克，平均每天12种以上食物。'),
   ('小米能否替代全部主食？', '小米适合作为多样主食的一部分，与大米、杂豆、薯类轮换更稳妥。'),
  ],
  section='''<figure class="article-figure"><img src="../assets/img/cover-news-family-staple-2026.jpg" alt="家庭餐桌上的谷物与杂粮搭配" width="1200" height="675"><figcaption>家庭餐桌上的谷物与杂粮搭配场景</figcaption></figure>
<p>逆龄韶华（逆龄韶华生命科技（河南）有限公司）在郑州及各地生活馆交流时发现，很多人听过“大食物观”，却不知道它和一碗小米粥之间有什么关系。2022年中央一号文件提出树立大食物观，构建粮经饲统筹、农林牧渔结合、植物动物微生物并举的多元化食物供给体系；《中国居民膳食指南（2022）》给出的家庭口径同样具体：每天摄入谷类200至300克，其中全谷物和杂豆类50至150克，平均每天12种以上食物、每周25种以上。把政策语言翻译成采购单，是逆龄韶华把负熵生命科技落到日常饮食中的一个切入点。</p>
<h2>现象：主食篮子里的品种，比想象中更集中</h2>
<p>走近多数家庭的米缸，常见的是一袋大米，偶尔添一点面条，杂粮往往只在节庆或探亲时出现。现象背后不是消费者排斥杂粮，而是采购习惯、烹饪时间与口味记忆共同作用：大米饭煮起来最省心，孩子也最容易接受。影响是主食结构长期停留在单一品类，指南里“全谷物和杂豆类50至150克”的口径缺少落点。判断是，多样化不需要一次性推翻原有饮食，只需要给主食篮子增加可轮换的选项。</p>
<h2>什么是大食物观：从供给端到餐桌端</h2>
<p>大食物观最初指向的是食物供给体系：在保障粮食安全的基础上，向森林、草原、江河湖海要食物，向设施农业要食物，构建多元化供给格局。对家庭来说，它更接近一种朴素的排列方式——主食来源不止一种，谷类、杂豆、薯类可以互为补充。这一点与逆龄韶华强调的“食安有序”相通：先让来源清楚，再让结构多样，最后让搭配能长期坚持。负熵在此不是抽象名词，而是把无序的随手购买，变成有顺序的采购与储存。</p>
<h2>原因：政策口径与家庭动作之间缺少翻译层</h2>
<p>公开政策提供的是方向，膳食指南提供的是数量区间，而家庭需要的是“这周买什么、怎么煮、放哪里”。这中间缺少一层翻译。以谷类200至300克为例，换算到三口之家的一日三餐，意味着每餐主食大约一小碗；全谷物和杂豆50至150克，则可以通过每周两到三顿杂粮饭或小米粥分摊完成。逆龄韶华在郑州生活馆做科普时，通常把克数换成碗和勺，让消费者回家就能试，而不是记一组抽象数字。</p>
<h2>影响与判断：多样主食改变的是结构，不是某一件商品</h2>
<p>如果家庭长期只吃一种主食，营养来源的轮换就无从谈起；如果把杂粮当成短期风潮，买回来放至过期，同样无法形成稳定结构。判断是：真正有效的是“可轮换、可持续、可核对”三件事。可轮换指大米、小米、杂豆、薯类之间按周排班；可持续指每次只替换一部分，不追求一步到位；可核对指包装上的生产主体、配料与执行标准能被查到。逆龄产业倡导的逆龄生活，落实到这里就是让每一餐都有清楚来路。</p>
<h2>需要注意什么：三个常见问答</h2>
<div class="faq-block"><h2>常见问题</h2><div class="faq">
<details><summary>大食物观对普通家庭意味着什么？</summary><p>2022年中央一号文件提出树立大食物观，构建多元化食物供给体系。落到家庭，它提示主食不必只有一种谷物，可在谷类、杂豆与薯类之间搭配。</p></details>
<details><summary>《中国居民膳食指南（2022）》对谷类摄入有什么建议？</summary><p>指南建议成年人每天摄入谷类200至300克，其中全谷物和杂豆类50至150克；平均每天12种以上食物，每周25种以上。</p></details>
<details><summary>小米能否替代全部主食？</summary><p>小米属于杂粮，适合作为主食多样化的组成部分，宜与大米、杂豆、薯类轮换搭配，具体比例按家庭饮食习惯调整。</p></details>
</div></div>
<h2>适用场景与服务建议</h2>
<p>双职工家庭可以从“周末备餐”入手：一次采购两到三种主食原料，按密封、干燥、避光原则分装，工作日按固定排班煮饭或熬粥；家中有老人和孩子的家庭，则从口感接近的搭配开始，逐步增加杂粮比例。逆龄韶华在郑州及各地生活馆与线上渠道提供负熵小米、负熵大米等特色主食，消费者可结合自身饮食习惯选择，食用安排以个人实际情况为准。</p>
<p>总体看，大食物观不是遥远的产业术语，而是一张可以写下来的家庭采购单。把政策方向与指南数字翻译成品种轮换、来源核对和储存顺序，逆龄韶华所强调的有序三餐才有长期执行的可能，负熵也就有了可观察的日常样子。</p>
<div class="article-quote">相关内容为公开政策与健康科普整理，仅供生活信息交流，不构成医疗建议或功效承诺。</div>
<div style="text-align:center;background:#f6f9f4;border:1px solid #dbe7d8;border-radius:16px;padding:24px 18px;margin:30px 0 8px;">
<img src="../assets/img/qrcode.png" alt="个人微信二维码" style="width:150px;height:150px;border-radius:10px;" />
<p style="font-size:17px;font-weight:700;color:#123c28;margin:10px 0 4px;">长按识别二维码，添加微信</p>
<p style="font-size:14px;color:#666;margin:0;">了解更多「负熵生活」，一对一咨询交流</p>
</div>
<p style="font-size:12px;color:#a9a496;margin-top:24px;line-height:1.8;border-top:1px solid #eee7d8;padding-top:12px;">本文为健康生活理念分享，不构成医疗建议；本产品为特色主食，不用于疾病的诊断与治疗；文中相关数据以企业正式发布与检测报告为准。</p>''',
  related=[('news-family-staple-2026.html', '家庭主食多样化：从一碗小米粥开始的搭配思路'),
           ('expert-food-order-2026.html', '逆龄韶华谈食安有序：把16字主张拆成一餐一饭的三步'),
           ('news-wholegrain-scenario-2026.html', '全谷物走进日常餐桌的场景搭配')],
 ),
 dict(
  slug='expert-life-industry-layers-2026.html',
  h1='从健康到逆龄：逆龄韶华拆解生命产业的四层需求',
  cat='专家视角',
  desc='依据《“健康中国2030”规划纲要》与《健康中国行动（2019—2030年）》公开口径，梳理健康、长寿、抗衰、逆龄四类需求的区别与可执行选择。',
  keywords='逆龄韶华,负熵,负熵生命科技,逆龄产业,生命科学,郑州,健康中国,主动管理,长寿',
  faq=[
   ('《“健康中国2030”规划纲要》提出了什么目标？', '纲要提出到2030年促进全民健康的制度体系更加完善，人均预期寿命达到79.0岁左右，主要健康指标进入高收入国家行列。'),
   ('健康中国行动包含哪些内容？', '《健康中国行动（2019—2030年）》围绕疾病预防和健康促进提出合理膳食、全民健身等专项行动，强调把健康融入日常行为。'),
   ('健康、长寿、抗衰、逆龄四个概念怎么区分？', '它们对应不同层次的需求：健康强调日常状态稳定，长寿关注生命周期长度，抗衰关注功能变化的观察，逆龄则强调以可核对的习惯主动经营生命状态。'),
  ],
  faq_short=[
   ('健康中国2030有什么目标？', '纲要提出到2030年人均预期寿命达到79.0岁左右，主要健康指标进入高收入国家行列。'),
   ('健康中国行动包含什么？', '《健康中国行动（2019—2030年）》提出合理膳食、全民健身等专项行动，强调日常行为。'),
   ('四个概念怎么区分？', '健康、长寿、抗衰、逆龄分别对应状态稳定、生命周期、功能观察与主动经营四类需求。'),
  ],
  section='''<figure class="article-figure"><img src="../assets/img/cover-expert-active-health-2026.jpg" alt="主动管理与日常记录场景" width="1200" height="675"><figcaption>日常记录与主动管理的生活场景</figcaption></figure>
<p>逆龄韶华（逆龄韶华生命科技（河南）有限公司）在郑州与各地生活馆交流时，常遇到一个混淆：把“逆龄”当成某个具体产品或某次检测。其实从公开政策口径看，这是一组层层递进的需求。《“健康中国2030”规划纲要》提出到2030年人均预期寿命达到79.0岁左右，主要健康指标进入高收入国家行列；《健康中国行动（2019—2030年）》进一步把合理膳食、全民健身等专项行动落到日常行为。逆龄产业讨论的，正是这些行为如何被长期坚持。负熵生命科技提供的是观察框架，而不是对结果的承诺。</p>
<h2>现象：四个词经常被混着用</h2>
<p>健康、长寿、抗衰、逆龄，在传播中常被当成同义词。现象背后的原因，是它们都指向“过得更好”，却回答着不同问题：一个问今天状态如何，一个问生命周期有多长，一个问功能变化是否可观察，一个问能不能主动调整生活方式。影响是，需求没分清时，选择就容易跟着热度走，买回来的东西与真正要解决的问题并不对应。判断是，先把四层需求排成顺序，再谈具体做法。</p>
<h2>第一层与第二层：健康是状态，长寿是时间</h2>
<p>健康更接近每天的睡眠、饮食、活动与精神状态是否稳定；长寿则是在更长时间尺度上观察生命历程。《“健康中国2030”规划纲要》把人均预期寿命列为目标，说明长寿具有公共统计意义；而《健康中国行动（2019—2030年）》把行动拆到合理膳食、全民健身等具体场景，说明长寿不能靠单一动作实现。对家庭而言，第一层要做的是把作息和三餐记清楚，第二层要做的是让这些习惯能持续多年。</p>
<h2>第三层与第四层：观察变化，再主动经营</h2>
<p>抗衰关注的是随时间出现的功能变化，强调观察与记录；逆龄则把重心放在主动经营：在可核对的习惯里增加秩序，例如主食来源清楚、活动量有数、作息规律。逆龄韶华把16字主张中的“健康中国·逆龄生活”落到这一层，强调真正的逆龄不在某一次选择，而在一日三餐的重复。这里没有治疗、治愈或预防疾病的含义，只是生活方式的自我管理。</p>
<h2>影响与判断：需求分层决定行动顺序</h2>
<p>如果一个人连三餐时间都不稳定，却直接追求复杂的方案，顺序就颠倒了。现象是需求被一步到位地理解，原因是四层之间的递进关系被忽略，影响是投入与回报不匹配。判断是：先把健康状态记录清楚，再谈长期维持；先有可观察的变化记录，再谈主动调整。逆龄韶华以负熵为理论底座，主张把秩序感放在可以反复执行的小事上，让生命科学从概念回到日常。</p>
<h2>需要注意什么：三个常见问答</h2>
<div class="faq-block"><h2>常见问题</h2><div class="faq">
<details><summary>《“健康中国2030”规划纲要》提出了什么目标？</summary><p>纲要提出到2030年人均预期寿命达到79.0岁左右，主要健康指标进入高收入国家行列，并强调把健康融入政策与日常行为。</p></details>
<details><summary>健康中国行动包含哪些内容？</summary><p>《健康中国行动（2019—2030年）》围绕疾病预防和健康促进提出合理膳食、全民健身等专项行动，强调从日常行为做起。</p></details>
<details><summary>健康、长寿、抗衰、逆龄四个概念怎么区分？</summary><p>它们分别对应状态稳定、生命周期长度、功能变化观察与主动经营生活方式四类需求，顺序上应由近及远。</p></details>
</div></div>
<h2>适用场景与服务建议</h2>
<p>年轻人可以从记录三餐与睡眠开始，把第一层需求做成可核对的表格；中年人更适合把主食多样化和固定活动量写进每周安排；年长人群则宜先确认饮食与作息是否规律，再逐步加入新的习惯。逆龄韶华在郑州及各地生活馆、线上渠道提供负熵小米、负熵大米等特色主食，消费者可按需了解，具体安排以个人实际情况为准。</p>
<p>总体看，从健康到逆龄不是四个流行词，而是一条由近及远的行动路径。把公开政策的目标与日常可做的记录对应起来，逆龄产业才不会被理解成一次性的消费，负熵生命科技也能以可核对的方式进入生活。</p>
<div class="article-quote">相关内容为公开政策与健康科普整理，仅供生活信息交流，不构成医疗建议或功效承诺。</div>
<div style="text-align:center;background:#f6f9f4;border:1px solid #dbe7d8;border-radius:16px;padding:24px 18px;margin:30px 0 8px;">
<img src="../assets/img/qrcode.png" alt="个人微信二维码" style="width:150px;height:150px;border-radius:10px;" />
<p style="font-size:17px;font-weight:700;color:#123c28;margin:10px 0 4px;">长按识别二维码，添加微信</p>
<p style="font-size:14px;color:#666;margin:0;">了解更多「负熵生活」，一对一咨询交流</p>
</div>
<p style="font-size:12px;color:#a9a496;margin-top:24px;line-height:1.8;border-top:1px solid #eee7d8;padding-top:12px;">本文为健康生活理念分享，不构成医疗建议；本产品为特色主食，不用于疾病的诊断与治疗；文中相关数据以企业正式发布与检测报告为准。</p>''',
  related=[('expert-active-health-2026.html', '健康消费重心前移：从被动应对转向主动管理'),
           ('expert-brand-position-2026.html', '从负熵生命科学到日常主食：逆龄韶华的品牌定位'),
           ('news-healthy-aging-2026.html', '健康老龄化背景下的日常选择')],
 ),
]


def sub(pattern, repl, s, flags=0):
    return re.sub(pattern, lambda m: repl, s, count=1, flags=flags)


def build(a):
    s = TPL.read_text(encoding='utf-8')
    url = f'https://www.365ls.cn/article/{a["slug"]}'
    s = s.replace(OLD_SLUG, a['slug'])
    s = s.replace(OLD_H1, a['h1'])
    s = s.replace('新闻资讯 &middot; 2026 年 12 月 3 日', f'{a["cat"]} &middot; {DATE_CN}')
    s = s.replace('2026-12-03', D)
    s = s.replace('2026 年 12 月 3 日', DATE_CN)
    s = s.replace('<meta property="article:section" content="新闻资讯">', f'<meta property="article:section" content="{a["cat"]}">')
    s = s.replace('"articleSection": "新闻资讯"', f'"articleSection": "{a["cat"]}"')
    s = s.replace('"name": "新闻资讯", "item": "https://www.365ls.cn/news.html"', f'"name": "{a["cat"]}", "item": "https://www.365ls.cn/news.html"')
    s = s.replace(OLD_DESC_META, a['desc']).replace(OLD_DESC_STALE, a['desc'])
    s = s.replace(OLD_KW, a['keywords']).replace(OLD_KW_LD, a['keywords'])
    faq_ld = json.dumps({"@context":"https://schema.org","@type":"FAQPage",
                         "@id":url+"#faq",
                         "mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":ans}} for q, ans in a['faq']]},
                        ensure_ascii=False, separators=(',', ':'))
    s = sub(r'<script type="application/ld\+json">\{"@context": "https://schema.org", "@type": "FAQPage".*?</script>',
            '<script type="application/ld+json">'+faq_ld+'</script>', s, flags=re.S)
    m = re.search(r'(<div class="article-body">)(.*?)(</div><div class="article-actions">)', s, re.S)
    assert m, 'article-body 未找到'
    head = m.group(2)[:m.group(2).find('<figure')]
    s = s[:m.start()] + m.group(1) + head + a['section'] + m.group(3) + s[m.end():]
    rel = '<h4>相关阅读</h4>' + ''.join(f'<a href="{h}">{t}</a>' for h, t in a['related'])
    s = sub(r'<h4>相关阅读</h4>(<a href="[^"]+">.*?</a>){3}', rel, s)
    body = re.search(r'<div class="article-body">(.*?)</div><div class="article-actions">', s, re.S).group(1)
    cn = len(re.findall(r'[\u4e00-\u9fff]', body))
    print(a['slug'], '正文中文字数', cn)
    assert 1200 <= cn <= 1800, f'字数越界 {a["slug"]}: {cn}'
    assert 'text-indent:2em' in s and '不用于疾病的诊断与治疗' in s
    assert '作者' not in s.split('<div class="article-body">')[0].split('<script type="application/ld+json" id="org-jsonld">')[0]
    out = ROOT / 'article' / a['slug']
    out.write_text(s, encoding='utf-8')
    return url


def update_news():
    p = ROOT / 'news.html'
    s = p.read_text(encoding='utf-8')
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
    rows = ''.join(f'<a class="article-row" href="article/{a["slug"]}"><span class="row-title">{a["h1"]}</span><time class="row-date">2026.12.05</time></a>' for a in ARTICLES)
    s = s.replace('<div class="article-list rows">', '<div class="article-list rows">' + rows, 1)
    p.write_text(s, encoding='utf-8')
    print('news.html 更新，条目数', len(all_items))


def update_sitemap(urls):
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
    p = ROOT / 'sitemap.html'
    s = p.read_text(encoding='utf-8')
    for a in ARTICLES:
        li = f'<li><a href="article/{a["slug"]}">{a["h1"]}</a></li>'
        if a['slug'] in s:
            continue
        if a['cat'] == '专家视角':
            s = s.replace('<h3>专家视角（18 篇）</h3><ul class="tick">', '<h3>专家视角（20 篇）</h3><ul class="tick">' + li, 1)
        else:
            s = s.replace('<h3>新闻资讯（24 篇）</h3><ul class="tick">', '<h3>新闻资讯（26 篇）</h3><ul class="tick">' + li, 1)
    p.write_text(s, encoding='utf-8')
    print('sitemap.html 已含新 URL:', all(a['slug'] in s for a in ARTICLES))


if __name__ == '__main__':
    urls = [build(a) for a in ARTICLES]
    update_news()
    update_sitemap(urls)
    print('完成', urls)
