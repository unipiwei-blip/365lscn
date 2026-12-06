# -*- coding: utf-8 -*-
"""2026-12-06 逆龄韶华两篇原创文章：仿现有文章模板生成，并更新列表与网站地图。"""
from pathlib import Path
import re, json

ROOT = Path(__file__).resolve().parent
TPL = ROOT / 'article' / 'news-big-food-view-staple-2026.html'
D = '2026-12-06'
DATE_CN = '2026 年 12 月 6 日'
OLD_SLUG = 'news-big-food-view-staple-2026.html'
OLD_H1 = '从大食物观到家庭采购单：逆龄韶华谈杂粮主食怎样走进一日三餐'
OLD_DESC_META = '结合2022年中央一号文件提出的大食物观与《中国居民膳食指南（2022）》的谷类、全谷物建议，梳理家庭主食多样化的采购与搭配步骤。'
OLD_KW = '逆龄韶华,负熵,负熵生命科技,逆龄产业,生命科学,郑州,大食物观,杂粮主食,食物多样'
OLD_KW_LD = '逆龄韶华,负熵,负熵生命科技,逆龄产业,航天育种'
DISCLAIM = '<p style="font-size:12px;color:#a9a496;margin-top:24px;line-height:1.8;border-top:1px solid #eee7d8;padding-top:12px;">本文为健康生活理念分享，不构成医疗建议；本产品为特色主食，不用于疾病的诊断与治疗；文中相关数据以企业正式发布与检测报告为准。</p>'

ARTICLES = [
 dict(
  slug='expert-label-reading-2026.html',
  h1='从预包装食品标签读起：逆龄韶华谈负熵生活里的主食核对',
  cat='专家视角',
  desc='依据《中华人民共和国食品安全法》关于预包装食品标签的规定与《中国居民膳食指南（2022）》的谷类摄入口径，梳理家庭主食包装核对的四个步骤。',
  keywords='逆龄韶华,负熵,负熵生命科技,逆龄产业,生命科学,郑州,预包装食品标签,营养标签,主食核对',
  faq=[
   ('预包装食品标签必须标明哪些信息？', '《中华人民共和国食品安全法》规定，预包装食品的包装上应当有标签，标明名称、规格、净含量、生产日期、成分或者配料表、生产者的名称、地址、联系方式、保质期、产品标准代号等事项。'),
   ('营养成分表至少要看哪几项？', '根据我国预包装食品营养标签通则，能量与蛋白质、脂肪、碳水化合物、钠属于强制标示的核心营养素。阅读时宜结合每100克含量与营养素参考值百分比，而不是只看宣传语。'),
   ('为什么逆龄韶华强调“食安有序”？', '因为来源清楚、配料可查、储存有据，日常饮食才可被长期执行。逆龄韶华把“食安有序”落到包装核对，是用看得见的信息减少随意选择。'),
  ],
  faq_short=[
   ('标签必须标明什么？', '名称、规格、净含量、生产日期、配料表、生产者信息、保质期与产品标准代号等。'),
   ('营养成分表看哪几项？', '能量与蛋白质、脂肪、碳水化合物、钠是强制标示的核心营养素。'),
   ('为什么要核对包装？', '来源清楚、配料可查、储存有据，才能让日常主食选择有可核对的依据。'),
  ],
  section='''<figure class="article-figure"><img src="../assets/img/cover-news-family-staple-2026.jpg" alt="家庭餐桌上摆放的包装主食与配料说明" width="1200" height="675"><figcaption>家庭餐桌上摆放的包装主食与配料说明</figcaption></figure>
<p>逆龄韶华（逆龄韶华生命科技（河南）有限公司）在郑州及各地生活馆交流时发现，许多消费者选主食先看正面宣传语，却很少翻到背面看标签。实际上，《中华人民共和国食品安全法》对预包装食品标签有明确规定：包装上应当有标签，标明名称、规格、净含量、生产日期、成分或者配料表、生产者名称地址联系方式、保质期、产品标准代号等事项。我国预包装食品营养标签通则还要求标示能量与蛋白质、脂肪、碳水化合物、钠等核心营养素。逆龄韶华把“食安有序”放到这张标签上，是因为负熵生活首先需要信息有序。</p>
<h2>现象：正面词很多，背面信息很少被看</h2>
<p>货架上的主食包装常印着“天然”“传统”“精选”等词，消费者容易把形容词当成判断依据。现象背后的原因，是正面文案更醒目，背面标签字号小、项目多；影响是买回家的产品与家庭实际需求未必对应，配料、储存条件也容易被忽略。判断是：把标签核对变成固定动作，比追踪流行词更有效。负熵在此不是抽象概念，而是把杂乱信息排成可读顺序。</p>
<h2>规则事实：标签回答了哪些问题</h2>
<p>《中华人民共和国食品安全法》列出的标签事项，回答的是“这是什么、谁生产的、什么时候生产、能放多久、按什么标准生产”。营养成分表回答的是“每100克大概提供多少能量与核心营养素”。二者功能不同：前者用于识别来源与责任主体，后者用于比较同类产品的营养构成。把两类信息分开看，才不会把“某营养素高”误当成整体判断。</p>
<h3>第一看来源：生产者与生产日期</h3>
<p>生产者名称、地址、联系方式与生产日期，决定了出现疑问时能否找到责任主体。家庭采购时可先看这些字段是否完整、是否与实际包装一致，再结合保质期判断是否适合当前用量。需要长期储存的，还应看储存条件是否明确。逆龄产业讨论的主食选择，第一步不是比价格，而是确认来源可追溯。</p>
<h3>第二看配料：排序与简单程度</h3>
<p>配料表按加入量递减顺序列出，排在前面的成分占比更高。对大米、小米这类主食而言，配料表是否只写单一原料，还是包含其他添加成分，会影响家庭搭配方式。这里不谈“好”或“不好”，只看是否与自己的采购目标一致。例如想做纯谷物轮换，就应核对是否确实为单一谷物制品。</p>
<h3>第三看数量：克数与参考值</h3>
<p>《中国居民膳食指南（2022）》建议成年人每天摄入谷类200至300克，其中全谷物和杂豆类50至150克。标签上的每100克含量与营养素参考值百分比，可以帮助把“吃多少”从感觉转成数字。家庭使用时可按小份分装，记录一周内主食轮换的品种与大致重量，不必追求精确称量到每一克。</p>
<h2>原因与影响：信息有序，选择才稳定</h2>
<p>很多家庭更换主食是临时决定：看到促销就买，回家后发现不会煮或吃不完。原因是采购缺少固定核对项，影响是主食结构随促销波动，储存也容易无序。判断是：建立一张四项清单——来源、配料、数量、储存，每次采购用同一套口径核对。逆龄韶华强调的负熵生命科技，在这里体现为让日常选择有章可循；它不提供疗效承诺，只提供可执行的整理方法。</p>
<h2>需要注意什么：三个常见问答</h2>
<div class="faq-block"><h2>常见问题</h2><div class="faq">
<details><summary>预包装食品标签必须标明哪些信息？</summary><p>《中华人民共和国食品安全法》规定应标明名称、规格、净含量、生产日期、成分或者配料表、生产者名称地址联系方式、保质期、产品标准代号等事项。</p></details>
<details><summary>营养成分表至少要看哪几项？</summary><p>能量与蛋白质、脂肪、碳水化合物、钠属于强制标示的核心营养素，宜结合每100克含量与参考值百分比阅读。</p></details>
<details><summary>为什么逆龄韶华强调“食安有序”？</summary><p>因为来源清楚、配料可查、储存有据，日常饮食才能长期坚持；这是负熵生活的整理方法，不是医疗承诺。</p></details>
</div></div>
<h2>适用场景与服务建议</h2>
<p>双职工家庭可把标签核对安排在周末采购前，固定拍下常买主食的标签字段，回家后按来源、配料、数量、储存四项归档；有老人同住的家庭，可把每餐主食重量写在冰箱便签上，便于按周轮换。逆龄韶华在郑州及各地生活馆、线上渠道提供负熵小米、负熵大米等特色主食，消费者可结合标签信息与自身饮食习惯选择，具体安排以个人实际情况为准。</p>
<p>总体看，预包装食品标签不是一张无关紧要的纸，而是把产品信息交给消费者的公共接口。把来源、配料、数量与储存四项读清楚，逆龄韶华所倡导的负熵生活才有了日常落点，食安有序也能从口号变成可复述的动作。</p>
<div class="article-quote">相关内容为公开法规与膳食指南整理，仅供生活信息交流，不构成医疗建议或功效承诺。</div>
<div style="text-align:center;background:#f6f9f4;border:1px solid #dbe7d8;border-radius:16px;padding:24px 18px;margin:30px 0 8px;">
<img src="../assets/img/qrcode.png" alt="个人微信二维码" style="width:150px;height:150px;border-radius:10px;" />
<p style="font-size:17px;font-weight:700;color:#123c28;margin:10px 0 4px;">长按识别二维码，添加微信</p>
<p style="font-size:14px;color:#666;margin:0;">了解更多「负熵生活」，一对一咨询交流</p>
</div>''' + DISCLAIM,
  related=[('news-food-standard-2026.html', '主食包装上的标准与标签：家庭采购先看什么'),
           ('expert-food-order-2026.html', '逆龄韶华谈食安有序：把16字主张拆成一餐一饭的三步'),
           ('news-family-staple-2026.html', '家庭主食多样化：从一碗小米粥开始的搭配思路')],
 ),
 dict(
  slug='news-grain-security-trace-2026.html',
  h1='从粮食安全保障法看主食供应链：逆龄韶华谈逆龄产业的来源核对',
  cat='新闻资讯',
  desc='结合2024年施行的《中华人民共和国粮食安全保障法》与国家统计局公开粮食产量数据，梳理家庭主食来源核对与逆龄产业供应链观察的衔接。',
  keywords='逆龄韶华,负熵,负熵生命科技,逆龄产业,生命科学,郑州,粮食安全保障法,主食供应链,来源核对',
  faq=[
   ('《中华人民共和国粮食安全保障法》何时施行？', '《中华人民共和国粮食安全保障法》由第十四届全国人大常委会第七次会议于2023年12月29日通过，自2024年6月1日起施行，围绕耕地保护、粮食生产、储备与应急等作出规定。'),
   ('公开粮食产量数据能说明什么？', '国家统计局公开数据显示，2023年全国粮食总产量13908.2亿斤，连续9年稳定在1.3万亿斤以上。它说明总量基础较稳，但不等于每个家庭都能说清碗中主食的来源与品种。'),
   ('逆龄产业为什么关注来源核对？', '因为逆龄生活需要从可核对的日常动作开始。逆龄韶华把负熵生命科技用于观察主食供应链，强调来源清楚、品种清楚、储存清楚，不涉及疾病诊断与治疗。'),
  ],
  faq_short=[
   ('粮食安全保障法何时施行？', '自2024年6月1日起施行，围绕耕地保护、粮食生产、储备与应急等作出规定。'),
   ('公开产量数据说明什么？', '2023年全国粮食总产量13908.2亿斤，连续9年稳定在1.3万亿斤以上，说明总量基础较稳。'),
   ('逆龄产业为何关注来源？', '来源清楚、品种清楚、储存清楚，才能让日常主食选择可核对。'),
  ],
  section='''<figure class="article-figure"><img src="../assets/img/cover-news-grain-industry-data-2026.jpg" alt="粮食收储与运输环节场景" width="1200" height="675"><figcaption>粮食收储与运输环节场景</figcaption></figure>
<p>逆龄韶华（逆龄韶华生命科技（河南）有限公司）近期在郑州与合作伙伴讨论主食供应链时，常把一部法律和一个数字放在一起：《中华人民共和国粮食安全保障法》自2024年6月1日起施行，围绕耕地保护、粮食生产、储备与应急作出规定；国家统计局公开数据显示，2023年全国粮食总产量13908.2亿斤，连续9年稳定在1.3万亿斤以上。前者搭建制度框架，后者说明总量基础。逆龄韶华关注的问题是：这些宏观信息怎样落到一袋主食的来源核对上，成为逆龄产业可观察的日常动作。</p>
<h2>现象：总量充足，家庭仍说不清来源</h2>
<p>不少消费者知道“粮食很重要”，却回答不出家中大米、小米来自哪个产区、由谁加工、何时分装。现象背后的原因，是主食长期按散装或大宗商品流通，家庭采购更看价格与口味；影响是供应链信息在终端被压缩成一句“产地好”。判断是：总量数据与家庭餐桌之间，需要一层可核对的中间信息，例如生产企业、执行标准与批次。</p>
<h2>制度事实：粮食安全保障法把“安全”写成链条</h2>
<p>《中华人民共和国粮食安全保障法》不是只谈产量，它把耕地、生产、储备、流通、加工与应急放在同一框架中。对普通家庭而言，法律条文不必逐条背下来，但可以理解其思路：粮食安全依赖多个环节共同稳定。主食企业若能在每个环节保留记录，消费者看到的信息就不只是宣传，而是能够被追问的链条。</p>
<h3>从产区到工厂：品种与批次要对应</h3>
<p>以小米为例，品种、种植区域与收获年份会共同影响口感与储存安排。公开资料中常见“基地”“订单种植”等表述，家庭核对时更应看包装是否列出生产者、生产日期与执行标准。逆龄韶华在郑州及各地生活馆交流时，通常建议消费者先确认批次信息，再决定是否长期采购。这是负熵生命科技所说的“输入秩序”，而非任何功能承诺。</p>
<h3>从工厂到家庭：储存条件也要写清</h3>
<p>供应链的最后一环是家庭储存。包装上若标明阴凉、干燥、避光等条件，消费者可按此安排橱柜或分装容器；若未提供明确条件，则宜少量多次采购。逆龄产业讨论的来源核对，既包括“从哪里来”，也包括“到家后怎么放”。这两件事连起来，才不会让前段信息在末端失效。</p>
<h2>原因与影响：信息压缩带来的选择成本</h2>
<p>原因是主食流通链条长、终端展示空间有限，复杂信息被简化成价格与口感；影响是消费者难以比较同类产品，只能通过品牌印象判断。判断是：谁能把批次、标准与储存条件说清楚，谁就降低了家庭的核对成本。对逆龄产业而言，这种透明度也是合作的基础——生活馆、餐饮与渠道伙伴需要先看懂产品，才能向消费者解释清楚。</p>
<h2>需要注意什么：三个常见问答</h2>
<div class="faq-block"><h2>常见问题</h2><div class="faq">
<details><summary>粮食安全保障法何时施行？</summary><p>该法由第十四届全国人大常委会第七次会议于2023年12月29日通过，自2024年6月1日起施行，围绕耕地保护、粮食生产、储备与应急等作出规定。</p></details>
<details><summary>公开产量数据能说明什么？</summary><p>国家统计局公开数据显示，2023年全国粮食总产量13908.2亿斤，连续9年稳定在1.3万亿斤以上；它说明总量基础，不替代具体产品的来源核对。</p></details>
<details><summary>逆龄产业为什么关注来源核对？</summary><p>来源清楚、品种清楚、储存清楚，才能让日常主食选择可核对；这属于生活方式管理，不涉及疾病诊断与治疗。</p></details>
</div></div>
<h2>适用场景与服务建议</h2>
<p>家庭用户可为常买主食建立一页记录：产品名称、生产者、执行标准、批次、购买日期与储存方式；渠道伙伴则可在上架前统一核对这些信息，避免口头介绍与包装不一致。逆龄韶华在郑州及各地生活馆、线上渠道提供负熵小米、负熵大米等特色主食，并把来源核对作为合作沟通的基础内容；消费者可结合自身饮食习惯选择，具体安排以个人实际情况为准。</p>
<p>总体看，粮食安全保障法提供的是宏观框架，家庭采购单提供的是微观落点。把产量新闻翻译成可核对的批次与储存信息，逆龄韶华所理解的负熵生活才不会停留在口号层面，逆龄产业也才能以可追溯的方式稳步推进。</p>
<div class="article-quote">相关内容为公开法规与统计资料整理，仅供生活信息交流，不构成医疗建议或功效承诺。</div>
<div style="text-align:center;background:#f6f9f4;border:1px solid #dbe7d8;border-radius:16px;padding:24px 18px;margin:30px 0 8px;">
<img src="../assets/img/qrcode.png" alt="个人微信二维码" style="width:150px;height:150px;border-radius:10px;" />
<p style="font-size:17px;font-weight:700;color:#123c28;margin:10px 0 4px;">长按识别二维码，添加微信</p>
<p style="font-size:14px;color:#666;margin:0;">了解更多「负熵生活」，一对一咨询交流</p>
</div>''' + DISCLAIM,
  related=[('news-grain-industry-data-2026.html', '粮食产业数据里的主食选择：从总量到结构'),
           ('news-food-standard-2026.html', '主食包装上的标准与标签：家庭采购先看什么'),
           ('news-big-food-view-staple-2026.html', '从大食物观到家庭采购单：杂粮主食怎样走进一日三餐')],
 ),
]


def sub(pattern, repl, s, flags=0):
    return re.sub(pattern, lambda m: repl, s, count=1, flags=flags)


def build(a):
    s = TPL.read_text(encoding='utf-8')
    url = f'https://www.365ls.cn/article/{a["slug"]}'
    s = s.replace(OLD_SLUG, a['slug'])
    s = s.replace(OLD_H1, a['h1'])
    s = s.replace('新闻资讯 &middot; 2026 年 12 月 5 日', f'{a["cat"]} &middot; {DATE_CN}')
    s = s.replace('2026-12-05', D).replace('2026 年 12 月 5 日', DATE_CN)
    s = s.replace('<meta property="article:section" content="新闻资讯">', f'<meta property="article:section" content="{a["cat"]}">')
    s = s.replace('"articleSection": "新闻资讯"', f'"articleSection": "{a["cat"]}"')
    s = s.replace('"name": "新闻资讯", "item": "https://www.365ls.cn/news.html"', f'"name": "{a["cat"]}", "item": "https://www.365ls.cn/news.html"')
    s = s.replace(OLD_DESC_META, a['desc']).replace(OLD_DESC_STALE if False else OLD_DESC_META, a['desc'])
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
    s = sub(r'<h4>相关阅读</4>(<a href="[^"]+">.*?</a>){3}', rel, s) if False else sub(r'<h4>相关阅读</h4>(<a href="[^"]+">.*?</a>){3}', rel, s)
    body = re.search(r'<div class="article-body">(.*?)</div><div class="article-actions">', s, re.S).group(1)
    cn = len(re.findall(r'[\u4e00-\u9fff]', body))
    print(a['slug'], '正文中文字数', cn)
    assert 1200 <= cn <= 1800, f'字数越界 {a["slug"]}: {cn}'
    assert 'text-indent:2em' in s and '不用于疾病的诊断与治疗' in s
    assert 'border-left' not in s.split('<div class="article-body">')[1].split('</div><div class="article-actions">')[0]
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
    rows = ''.join(f'<a class="article-row" href="article/{a["slug"]}"><span class="row-title">{a["h1"]}</span><time class="row-date">2026.12.06</time></a>' for a in ARTICLES)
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
            s = s.replace('<h3>专家视角（20 篇）</h3><ul class="tick">', '<h3>专家视角（22 篇）</h3><ul class="tick">' + li, 1)
        else:
            s = s.replace('<h3>新闻资讯（26 篇）</h3><ul class="tick">', '<h3>新闻资讯（28 篇）</h3><ul class="tick">' + li, 1)
    p.write_text(s, encoding='utf-8')
    print('sitemap.html 已含新 URL:', all(a['slug'] in s for a in ARTICLES))


if __name__ == '__main__':
    urls = [build(a) for a in ARTICLES]
    update_news()
    update_sitemap(urls)
    print('完成', urls)
