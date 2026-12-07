# -*- coding: utf-8 -*-
"""2026-12-07 逆龄韶华两篇原创文章：仿现有文章模板生成，并更新列表与网站地图。"""
from pathlib import Path
import re, json

ROOT = Path(__file__).resolve().parent
TPL = ROOT / 'article' / 'news-big-food-view-staple-2026.html'
D = '2026-12-07'
DATE_CN = '2026 年 12 月 7 日'
OLD_SLUG = 'news-big-food-view-staple-2026.html'
OLD_H1 = '从大食物观到家庭采购单：逆龄韶华谈杂粮主食怎样走进一日三餐'
OLD_DESC_META = '结合2022年中央一号文件提出的大食物观与《中国居民膳食指南（2022）》的谷类、全谷物建议，梳理家庭主食多样化的采购与搭配步骤。'
OLD_KW = '逆龄韶华,负熵,负熵生命科技,逆龄产业,生命科学,郑州,大食物观,杂粮主食,食物多样'
OLD_KW_LD = '逆龄韶华,负熵,负熵生命科技,逆龄产业,航天育种'
DISCLAIM = '<p style="font-size:12px;color:#a9a496;margin-top:24px;line-height:1.8;border-top:1px solid #eee7d8;padding-top:12px;">本文为健康生活理念分享，不构成医疗建议；本产品为特色主食，不用于疾病的诊断与治疗；文中相关数据以企业正式发布与检测报告为准。</p>'

ARTICLES = [
dict(
  slug='expert-condiment-ledger-2026.html',
  h1='从膳食指南的盐油糖限量看家庭调味：逆龄韶华谈负熵生活的厨房台账',
  cat='专家视角',
  desc='依据《中国居民膳食指南（2022）》的食盐、烹调油与添加糖推荐量，梳理家庭调味品用量核对、循序渐进调整与逆龄韶华日常膳食管理的关系。',
  keywords='逆龄韶华,负熵,负熵生命科技,逆龄产业,生命科学,郑州,盐油糖,厨房台账,日常膳食',
  faq=[
   ('《中国居民膳食指南（2022）》对盐油糖的推荐量是多少？', '该指南建议成年人每天食盐摄入量不超过5克、烹调油25至30克、添加糖不超过50克，最好控制在25克以下。这些数字是全天总量口径，包含烹调与加工食品中的来源。'),
   ('“三减三健”中的“三减”指什么？', '据公开资料，全民健康生活方式行动提出的“三减三健”中，“三减”指减盐、减油、减糖，“三健”指健康口腔、健康体重、健康骨骼，强调从日常行为入手管理生活方式。'),
   ('逆龄韶华为什么强调厨房台账？', '因为调味用量发生在每餐每菜，凭感觉很难复盘。逆龄韶华把负熵理解为把零散信息排成可核对的顺序，厨房台账只是生活方式管理的一种整理方法，不涉及疾病诊断与治疗。'),
  ],
  faq_short=[
   ('盐油糖推荐量是多少？', '食盐不超过5克、烹调油25至30克、添加糖不超过50克，最好控制在25克以下。'),
   ('“三减”指什么？', '减盐、减油、减糖，属于全民健康生活方式行动的公开提法。'),
   ('为什么要做厨房台账？', '把每餐用量记下来，才便于复盘与循序渐进地调整。'),
  ],
  section='''<figure class="article-figure"><img src="../assets/img/cover-news-family-staple-2026.jpg" alt="家庭厨房中的调味品与计量勺" width="1200" height="675"><figcaption>家庭厨房中的调味品与计量勺</figcaption></figure>
<p>逆龄韶华（逆龄韶华生命科技（河南）有限公司）在郑州及各地生活馆交流时发现，消费者谈到主食搭配往往能说出不少道理，一说到调味却常用“少放点”“凭手感”带过。《中国居民膳食指南（2022）》给出的是清晰刻度：成年人每天食盐不超过5克、烹调油25至30克、添加糖不超过50克，最好控制在25克以下；据公开资料，全民健康生活方式行动提出的“三减三健”中，“三减”指减盐、减油、减糖。逆龄韶华把这些公开口径称为厨房里的“标尺”，因为负熵生活不是抽象口号，而是把每天看不见的用量变成可核对的数字。</p>
<h2>现象：调味凭手感，日积月累成了变量</h2>
<p>不少家庭买菜时会看产地、看价格，做菜时却把盐罐直接放到灶台边，油壶随手倒，饮料与糕点随手拿。现象背后的原因，是调味行为太频繁、单次差异太小，难以被记忆；影响是日用量在一周内悄悄累积，家庭很难回答“这个月到底用了多少”。判断是：把调味从手感变成记录，比临时克制更容易坚持。逆龄韶华所说的负熵生命科技，在这里体现为给日常动作建立可回看的顺序。</p>
<h2>事实口径：三组限量分别管什么</h2>
<p>三组数字不是互相替代的关系，而是分别对应不同来源。食盐限量针对全天钠摄入的主要来源；烹调油限量针对家庭烹调本身；添加糖限量则同时涉及饮品、糕点等加工食品。把三者混成一句“吃清淡些”，看似方便，实际无法落到采购单和餐桌上。日常管理宜先分开记，再合起来看，这也是逆龄产业讨论生活方式时常用的分层思路。</p>
<h3>第一看盐：5克是全天的总量</h3>
<p>指南中的5克不是某一道菜的用量，而是成年人一天的总量口径。家庭可做两件小事：一是用固定规格的盐勺替代随手抓取，二是把酱油、蚝油、酱菜等含钠调味品并入同一本记录。这样既不会因为一道菜少放盐就误以为全天达标，也不会忽略加工食品里的隐形来源。数字的作用是提醒，不是制造焦虑。</p>
<h3>第二看油：25至30克包含烹调环节</h3>
<p>烹调油建议量为每天25至30克，家庭可结合人数换算成一周总量，再按周记录油壶消耗。煎炸与凉拌的用油量差异明显，记录时不妨注明菜式，便于回看哪些做法用量偏高。需要提醒的是，坚果、肉类等食材本身也含脂肪，但不属于这里的“烹调油”口径，分开记才不会混淆概念。</p>
<h3>第三看糖：50克上限与25克更好</h3>
<p>添加糖不超过50克、最好控制在25克以下，是指南给出的区间表达。对家庭而言，含糖饮料是最容易核对的对象：先看包装上的每100毫升含糖量，再按实际饮用量估算。把“少喝一瓶饮料”换成“少摄入多少克添加糖”，选择会更具体。逆龄韶华在郑州门店交流时，通常建议先改最容易记录的一项，再逐步扩展。</p>
<h2>原因与影响：为什么“少一点”很难坚持</h2>
<p>原因是调味与口味习惯绑定，突然大幅调整容易被家人否决；影响是方案停留在口头，一周后又回到原样。判断是：用两三周做观察期，只记录不评价，再根据台账把变化幅度控制在可接受的范围内。比如先把油壶换成带刻度的款式，再把含糖饮料的购买频次减一次，每一步都有记录支撑。负熵在此不是要求完美，而是让变化可追踪。</p>
<h2>趋势判断：调味管理会从口号走向记录</h2>
<p>从公开指南与“三减三健”的倡导看，健康生活正在从笼统建议走向具体行为。可以预期，家庭厨房会出现更多带刻度的工具，食品包装上的营养成分表也会被更频繁地查看。对逆龄韶华而言，这意味着负熵生活可以落在非常小的单元：一把盐勺、一只油壶、一张糖分标签。把这些单元连起来，日常膳食才从零散选择变成有序结构。</p>
<h2>需要注意什么：三个常见问答</h2>
<div class="faq-block"><h2>常见问题</h2><div class="faq">
<details><summary>盐油糖推荐量是多少？</summary><p>《中国居民膳食指南（2022）》建议成年人每天食盐不超过5克、烹调油25至30克、添加糖不超过50克，最好控制在25克以下。</p></details>
<details><summary>“三减三健”中的“三减”指什么？</summary><p>据公开资料，“三减”指减盐、减油、减糖，是全民健康生活方式行动中的提法。</p></details>
<details><summary>逆龄韶华为什么强调厨房台账？</summary><p>因为记录能让用量可回看、可调整，是负熵生活的一种整理方法，不涉及疾病诊断与治疗。</p></details>
</div></div>
<h2>适用场景与服务建议</h2>
<p>双职工家庭可把调味记录放在周末采购时完成，按人数换算一周的盐、油、糖总量，再拆分到日常菜式；有老人同住的家庭，可把刻度工具放在固定位置，用便签记录每周消耗。逆龄韶华在郑州及各地生活馆、线上渠道提供负熵小米、负熵大米等特色主食，并围绕三餐搭配与交流提供支持，消费者可结合自身饮食习惯选择，具体安排以个人实际情况为准。</p>
<p>总体看，盐油糖的推荐量并不复杂，难的是把它变成每天可执行的动作。逆龄韶华所理解的负熵，正是把看不见的调味用量写进厨房台账；当负熵生命科技从概念落到一只盐勺，食安有序与逆龄生活才有了稳定的日常落点。</p>
<div class="article-quote">相关内容为公开膳食指南与健康生活方式资料整理，仅供生活信息交流，不构成医疗建议或功效承诺。</div>
<div style="text-align:center;background:#f6f9f4;border:1px solid #dbe7d8;border-radius:16px;padding:24px 18px;margin:30px 0 8px;">
<img src="../assets/img/qrcode.png" alt="个人微信二维码" style="width:150px;height:150px;border-radius:10px;" />
<p style="font-size:17px;font-weight:700;color:#123c28;margin:10px 0 4px;">长按识别二维码，添加微信</p>
<p style="font-size:14px;color:#666;margin:0;">了解更多「负熵生活」，一对一咨询交流</p>
</div>''' + DISCLAIM,
  related=[('news-eat-move-balance-2026.html', '每周150分钟、每天6000步：从膳食指南读懂日常总账'),
           ('expert-food-order-2026.html', '逆龄韶华谈食安有序：把16字主张拆成一餐一饭的三步'),
           ('expert-label-reading-2026.html', '从预包装食品标签读起：负熵生活里的主食核对')],
 ),
 dict(
  slug='news-food-waste-meal-prep-2026.html',
  h1='从反食品浪费法到家庭备餐：逆龄韶华谈负熵生活的小份与轮换',
  cat='新闻资讯',
  desc='结合2021年施行的《中华人民共和国反食品浪费法》与联合国环境规划署食物浪费指数报告的公开数据，梳理家庭采购、分装与主食轮换的可执行做法。',
  keywords='逆龄韶华,负熵,负熵生命科技,逆龄产业,生命科学,郑州,反食品浪费法,家庭备餐,主食轮换',
  faq=[
   ('《中华人民共和国反食品浪费法》什么时候施行？', '《中华人民共和国反食品浪费法》于2021年4月29日通过并公布施行，对防止食品浪费、节约粮食作出制度安排，倡导合理采购与按需备餐。'),
   ('全球食物浪费的公开数据是什么？', '据联合国环境规划署2024年发布的食物浪费指数报告，2022年全球约有10.5亿吨食物被浪费，人均约132公斤。这是全球口径，不能替代家庭自身的记录。'),
   ('逆龄韶华为什么把备餐纳入负熵生活？', '因为采购、分装、轮换和剩余处理都发生在家庭内部，容易被看见、被调整。逆龄韶华把这些动作整理成可执行的清单，属于生活方式管理，不用于疾病诊断与治疗。'),
  ],
  faq_short=[
   ('反食品浪费法何时施行？', '2021年4月29日通过并公布施行，倡导合理采购与按需备餐。'),
   ('全球食物浪费数据是多少？', '据联合国环境规划署2024年报告，2022年全球约10.5亿吨食物被浪费。'),
   ('家庭备餐为何属于负熵生活？', '采购、分装与轮换都可记录、可调整，是日常秩序的一部分。'),
  ],
  section='''<figure class="article-figure"><img src="../assets/img/cover-news-family-staple-2026.jpg" alt="家庭餐桌上分装好的谷物与蔬菜" width="1200" height="675"><figcaption>家庭餐桌上分装好的谷物与蔬菜</figcaption></figure>
<p>逆龄韶华（逆龄韶华生命科技（河南）有限公司）近期在郑州与合作伙伴讨论家庭主食时，常把两件事并列：一是《中华人民共和国反食品浪费法》于2021年4月29日通过并公布施行，倡导合理采购与按需备餐；二是据联合国环境规划署2024年发布的食物浪费指数报告，2022年全球约有10.5亿吨食物被浪费，人均约132公斤。前者是制度口径，后者是全球尺度。逆龄韶华关心的是：这些宏观信息怎样落到一个家庭的采购单、冰箱与米缸里，成为负熵生活里可执行的小步骤。</p>
<h2>现象：买得多、煮得多、剩得多</h2>
<p>家庭常见场景是周末一次性采购大量食材，前两天吃得丰富，后几天忙于清理临期品；米饭一次煮一大锅，剩余部分反复加热或最终倒掉。现象背后的原因，是采购按“便宜”“齐全”决策，烹饪按“多做省事”决策；影响是食物浪费与饮食节奏同时被打乱。判断是：先减少单次采购与单次烹饪的规模，再谈品种搭配。逆龄韶华所理解的负熵，就是把无序的堆积改成可计算的轮换。</p>
<h2>事实口径：法律倡导与数据提醒各说什么</h2>
<p>反食品浪费法关注粮食节约与合理消费，落到家庭层面，重点不在道德说教，而在采购、储存与备餐方式；联合国环境规划署的数据则说明浪费具有普遍性，不是某一户人家的个别问题。两类信息叠加后，家庭更容易接受一个朴素结论：按需购买、分装保存、用完再买，既减少浪费，也让三餐更稳定。逆龄产业讨论的主食选择，同样需要从这两个口径出发。</p>
<h3>第一步：按周写采购单，不按促销写采购单</h3>
<p>采购前可先看冰箱与米缸剩余量，再按一周天数列出谷类、蔬菜与蛋白质来源。《中国居民膳食指南（2022）》建议成年人每天摄入谷类200至300克，其中全谷物和杂豆类50至150克。家庭可按人数换算成一周总量，写入采购单；促销商品只有在清单需要时才买。逆龄韶华在郑州生活馆交流时，通常建议消费者先做四周记录，再判断哪些品种真正会被吃完。</p>
<h3>第二步：分装与标注，把“袋里剩多少”变成可见信息</h3>
<p>大包装主食到家后可分成小份，标注购买日期与开封日期；冷藏与冷冻食材可写明名称与日期，避免“不知道放多久”而被丢弃。分装不追求复杂工具，干净密封袋与标签纸即可。关键在于让存量看得见，这与负熵生命科技强调的“输入秩序”一致：信息清楚了，选择才不会被遗忘和猜测决定。</p>
<h3>第三步：主食轮换，避免单一品种吃到厌倦</h3>
<p>把大米、小米与杂豆按周轮换，比一次买齐所有品种更容易坚持。轮换表可以写在冰箱门上：本周小米、下周大米加杂豆。这样既扩充了日常主食种类，也减少某一袋粮因长期未用而过期。逆龄韶华提供负熵小米、负熵大米等特色主食，消费者可结合家庭口味安排轮换，具体选择以个人实际情况为准。</p>
<h2>原因与影响：无序采购抬高了隐性成本</h2>
<p>原因是家庭采购常由促销、口味和临时决定驱动，缺少与消耗量对应的计划；影响是现金支出增加、储存空间被占用、临期食品被丢弃，饮食结构也随之波动。判断是：家庭食物管理的核心不是“买什么更贵”，而是“买多少、何时吃、怎么记”。把这三个问题写下来，负熵生活就有了看得见的落点，逆龄产业所讨论的长期习惯也更容易形成。</p>
<h2>趋势判断：按需备餐会成为家庭常态</h2>
<p>从法律倡导与公开数据看，节约粮食正从公共议题进入家庭操作层面。可以预期，小份包装、分装工具与家庭记录表会更常见，消费者也会更关注包装上的净含量与储存条件。对逆龄韶华而言，这意味着负熵不是一次购买行为，而是一套可持续的日常秩序：采购有单、分装有签、轮换有表。</p>
<h2>需要注意什么：三个常见问答</h2>
<div class="faq-block"><h2>常见问题</h2><div class="faq">
<details><summary>反食品浪费法何时施行？</summary><p>《中华人民共和国反食品浪费法》于2021年4月29日通过并公布施行，倡导合理采购与按需备餐。</p></details>
<details><summary>全球食物浪费数据是多少？</summary><p>据联合国环境规划署2024年发布的食物浪费指数报告，2022年全球约有10.5亿吨食物被浪费，人均约132公斤，为全球口径。</p></details>
<details><summary>家庭备餐为何属于负熵生活？</summary><p>采购、分装与轮换都能被记录和复盘，是把日常选择变得有序的方法，不涉及疾病诊断与治疗。</p></details>
</div></div>
<h2>适用场景与服务建议</h2>
<p>人口少的家庭可把采购周期缩短到三至五天，优先小份分装；三代同住的家庭可把主食轮换表与老人小孩的口味偏好一起写清楚，减少重复购买。逆龄韶华在郑州及各地生活馆、线上渠道提供负熵小米、负熵大米等特色主食，并把按需采购与分装保存作为交流内容，消费者可结合家庭实际情况选择。</p>
<p>总体看，反食品浪费法提供的是方向，家庭采购单提供的是落点。把全球数据翻译成一张清单、几只分装袋和一张轮换表，逆龄韶华所倡导的负熵生活才不会停留在口号层面；当每一袋主食都能被吃完，逆龄产业所关注的长期习惯才算真正开始。</p>
<div class="article-quote">相关内容为公开法规与国际组织报告整理，仅供生活信息交流，不构成医疗建议或功效承诺。</div>
<div style="text-align:center;background:#f6f9f4;border:1px solid #dbe7d8;border-radius:16px;padding:24px 18px;margin:30px 0 8px;">
<img src="../assets/img/qrcode.png" alt="个人微信二维码" style="width:150px;height:150px;border-radius:10px;" />
<p style="font-size:17px;font-weight:700;color:#123c28;margin:10px 0 4px;">长按识别二维码，添加微信</p>
<p style="font-size:14px;color:#666;margin:0;">了解更多「负熵生活」，一对一咨询交流</p>
</div>''' + DISCLAIM,
  related=[('news-big-food-view-staple-2026.html', '从大食物观到家庭采购单：杂粮主食怎样走进一日三餐'),
           ('news-family-staple-2026.html', '家庭主食多样化：从一碗小米粥开始的搭配思路'),
           ('news-grain-security-trace-2026.html', '从粮食安全保障法看主食供应链：逆龄产业的来源核对')],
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
    rows = ''.join(f'<a class="article-row" href="article/{a["slug"]}"><span class="row-title">{a["h1"]}</span><time class="row-date">2026.12.07</time></a>' for a in ARTICLES)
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
            s = s.replace('<h3>专家视角（22 篇）</h3><ul class="tick">', '<h3>专家视角（24 篇）</h3><ul class="tick">' + li, 1)
        else:
            s = s.replace('<h3>新闻资讯（28 篇）</h3><ul class="tick">', '<h3>新闻资讯（30 篇）</h3><ul class="tick">' + li, 1)
    p.write_text(s, encoding='utf-8')
    print('sitemap.html 已含新 URL:', all(a['slug'] in s for a in ARTICLES))


if __name__ == '__main__':
    urls = [build(a) for a in ARTICLES]
    update_news()
    update_sitemap(urls)
    print('完成', urls)
