#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""放課後等デイサービス（ロップ・コンパスマイル落合南長崎）のサイトを生成する。

出力先: afterschool/site/  … Cloudflare Pages がそのまま配信する（ルートディレクトリ afterschool、出力 site）。

写真とPDFは tools/fetch_assets.py が Google Drive から取得して site/assets/ に置く。
このスクリプトは HTML / robots.txt / sitemap.xml だけを書く。

問い合わせフォームの送信先は保育園サイトと同じ Worker の /api/inquiry（クロスオリジン）。
受信メールアドレスはこのリポジトリ（公開）には書かない。宛先の記号だけを送る。

求人の内容は content/recruit.json（既定値）から生成し、公開後は Worker の
/api/afterschool/recruit（管理画面で保存した内容）で表示を差し替える。
"""
import json
import pathlib
import sys

# GA4（測定 ID G-773Y7ZR3JX）。3サイト共通のタグは tools/trio_ga4.py に置く（2026-11-03）。
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "tools"))
from trio_ga4 import head_tag as _ga4_head_tag  # noqa: E402
GA4_TAG = _ga4_head_tag()

BASE = "https://afterschool.triocareer.jp"
WORKER = "https://trioland-social-publisher.mygate-jp.workers.dev"
API = WORKER + "/api/inquiry"
API_RECRUIT = WORKER + "/api/afterschool/recruit"
HOIKU = "https://hoiku.triocareer.jp"
CORP = "https://www.triocareer.jp/"
# Search Console の所有権確認（URL プレフィックス https://afterschool.triocareer.jp/・HTML タグ方式・2026-10-07 オーナーから受領）。
# 公開して問題ない値。消すと Search Console の確認が外れるので残すこと。
HERE = pathlib.Path(__file__).parent
OUT = HERE / "site"
V = "20261020-02"

SITE_NAME = "トリオキャリア 放課後等デイサービス"
RECRUIT = json.loads((HERE / "content" / "recruit.json").read_text(encoding="utf-8"))

# 事実は発達ナビ掲載（2026-09-18 確認）と旧サイトの記載から。距離は駅から施設までの直線距離ではなく経路距離の掲載値。
LOPP = dict(
    key="lopp", name="ロップ", full="放課後等デイサービス ロップ",
    zip="177-0052", addr="東京都練馬区関町東2-14-4 橋本ビル1階",
    ward="練馬区", town="関町東", street="関町東2-14-4 橋本ビル1階",
    tel="03-6904-7469",
    station="武蔵関",
    access=["西武新宿線「武蔵関」駅 徒歩約3分（約185m）",
            "西武新宿線「上石神井」駅 徒歩約16分（約1.3km）"],
    near_stations="東伏見駅・上井草駅・西武柳沢駅も近隣",
    # 営業時間とサービス提供時間を分けて書く（2026-10-20 中村さん）。お子さま向けの案内はサービス提供時間にそろえる
    open_hours="平日 10:00〜19:00／土日祝・長期休み 9:00〜18:00",
    hours="平日 13:30〜17:00／土日祝・長期休み 10:00〜16:00",   # サービス提供時間（長期休みは平日も：2026-10-20 中村さん）
    hours_ld=["Mo-Fr 10:00-19:00", "Sa-Su 09:00-18:00"],   # 営業時間
    holidays="基本的に毎日営業（年に数日の夏期休業・年末年始休業あり）",
    pickup="あり（練馬区・武蔵野市・西東京市）",
    pickup_note="武蔵関駅周辺（関町東・関町北・関町南）のほか、上石神井・石神井台、武蔵野市、西東京市方面の送迎はご相談ください。",
    capacity="10名（空き状況はお問い合わせください）",
    supports=["感覚統合療法", "遊戯療法・運動療法", "集団療育", "預かり支援"],
    staff="保育士・幼稚園教諭、児童指導員、理学療法士、社会福祉士",
    fee="おやつ代・レクリエーション代（実費）",
    photo="lopp-exterior.webp", photo_alt="放課後等デイサービス ロップ（練馬区関町東）の入口",
    logo="lopp-logo.webp", logo_w=600, logo_h=600,
    docs=[("支援プログラム（2025年2月）", "lopp-program-20250210.pdf"),
          ("事業所の自己評価表（2025年10月）", "lopp-self-assessment-20251008.pdf"),
          ("保護者評価表（2025年10月）", "lopp-guardian-assessment-20251008.pdf")],
    map="https://www.google.com/maps/search/?api=1&query=%E6%9D%B1%E4%BA%AC%E9%83%BD%E7%B7%B4%E9%A6%AC%E5%8C%BA%E9%96%A2%E7%94%BA%E6%9D%B12-14-4",
    job_label="保育士（正職員）を募集中",
)
COMPASS = dict(
    key="compass", name="コンパスマイル落合南長崎", full="放課後等デイサービス コンパスマイル落合南長崎",
    zip="171-0052", addr="東京都豊島区南長崎3-6-14 栄正印刷ビル",
    ward="豊島区", town="南長崎", street="南長崎3-6-14 栄正印刷ビル",
    tel="03-3565-6929",
    station="落合南長崎",
    access=["都営大江戸線「落合南長崎」駅 徒歩約5分（約354m）",
            "西武池袋線「椎名町」駅 徒歩約9分（約702m）"],
    near_stations="東長崎駅・中井駅・下落合駅も近隣",
    open_hours="平日 10:00〜19:00／土日祝・長期休み 9:00〜18:00",
    hours="平日 13:30〜17:30／土日祝・長期休み 10:00〜16:00",   # サービス提供時間（長期休みは平日も：2026-10-20 中村さん）
    hours_ld=["Mo-Fr 10:00-19:00", "Sa-Su 09:00-18:00"],   # 営業時間（日曜も営業：2026-10-20 オーナー）
    holidays="年末年始（日程は年によって異なります）",
    pickup="あり（営業日は全日実施。範囲はお問い合わせください）",
    pickup_note="南長崎・長崎・目白・要町・千早（豊島区）、西落合・中落合（新宿区）方面の送迎はご相談ください。",
    capacity="10名（空き状況はお問い合わせください）",
    supports=["遊びを中心とした支援", "運動・感覚遊び", "個別療育", "集団療育"],
    staff="保育士・幼稚園教諭、児童指導員、理学療法士",
    fee="利用料は世帯所得に応じた月額上限（0円／4,600円／37,200円）。おやつ代 1回50円、外部レクリエーション代 0〜2,000円（内容による）",
    photo="compass-exterior.webp", photo_alt="放課後等デイサービス コンパスマイル落合南長崎（豊島区南長崎）の入口",
    logo="compass-logo.webp", logo_w=700, logo_h=496,
    docs=[("支援プログラム（2025年3月）", "compass-program-20250301.pdf"),
          ("事業所の自己評価表（2026年5月）", "compass-self-assessment-20260501.pdf"),
          ("保護者評価表（2026年5月）", "compass-guardian-assessment-20260501.pdf")],
    map="https://www.google.com/maps/search/?api=1&query=%E6%9D%B1%E4%BA%AC%E9%83%BD%E8%B1%8A%E5%B3%B6%E5%8C%BA%E5%8D%97%E9%95%B7%E5%B4%8E3-6-14",
    job_label="パート・アルバイトを募集中",
)
FACILITIES = [LOPP, COMPASS]

# ロップの活動写真（旧サイトに掲載していたもの）。お子さまの顔はスタンプで隠してある。
# スタンプは外さないこと・顔が写った写真を追加しないこと（掲載許諾の範囲を超える）。
# 原本は 800x600（4 だけ 450x600）。表示幅はこれ以下に収めて引き伸ばさない。
ACT = {
    "park":  ("lopp-act-park.webp",  "公園の芝生で、職員と子どもたちが寝転んで遊んでいる様子", "公園の芝生で思いきり遊ぶ"),
    "kart":  ("lopp-act-kart.webp",  "子どもたちがゴーカートを運転し、職員が横で見守っている様子", "ゴーカートに挑戦"),
    "star":  ("lopp-act-star.webp",  "七夕飾りの下で、職員と子どもたちがピースをしている様子", "七夕の飾りの下でみんなでピース"),
    "craft": ("lopp-act-craft.webp", "職員と子どもが一緒に工作をしている様子", "職員と一緒に工作"),
    "train": ("lopp-act-train.webp", "電車の座席に職員と子どもが並んで座っている様子", "電車でおでかけ"),
}
FACE_NOTE = "写真はロップでの活動の様子です。お子さまのお顔はスタンプで隠しています。"


def act_img(key, cls="", lazy=True):
    f, alt, _ = ACT[key]
    c = f' class="{cls}"' if cls else ""
    l = ' loading="lazy"' if lazy else ""
    return f'<img{c} src="/assets/photos/{f}?v={V}" alt="{alt}"{l} decoding="async">'


# トップの自動スライド。写真の中にキャッチコピーを重ねる。
# (写真, alt, キャッチ, サブコピー, object-position)
HERO_SLIDES = [
    ("lopp-act-park.webp", ACT["park"][1], "遊びきる時間が、<br>成長の土台になる。", "公園の芝生で、思いきり。からだ全部で「楽しい」を感じる時間です。", "50% 45%"),
    ("lopp-act-kart.webp", ACT["kart"][1], "「やってみたい！」を、<br>まるごと応援。", "ゴーカートも、はじめての挑戦も。職員がとなりで見守ります。", "50% 55%"),
    ("lopp-act-star.webp", ACT["star"][1], "みんなで笑うと、<br>もっと楽しい。", "七夕、お花見、水遊び。季節の行事を子どもたちと一緒に。", "50% 50%"),
    ("lopp-act-craft.webp", ACT["craft"][1], "「できた！」を、<br>いっしょに喜ぶ。", "小さな「できた」が、自信と次の挑戦につながります。", "50% 58%"),
    ("lopp-act-train.webp", ACT["train"][1], "まちに出て、<br>世界をひろげる。", "電車でのおでかけも、ルールや順番を自然に学ぶ大切な経験です。", "50% 50%"),
    ("lopp-room.webp", "ロップの室内。トランポリン、バランスボール、ハンモックのある感覚遊びのスペース", "からだで感じて、<br>こころが整う。", "トランポリン、ハンモック、バランスボール。感覚を育てる遊び場です。", "50% 60%"),
    ("compass-playroom.webp", "コンパスマイル落合南長崎の遊戯スペース。トランポリンとボールプール", "跳んで、転がって、<br>好きに出会う。", "コンパスマイル落合南長崎にも、夢中になれる遊びがいっぱい。", "50% 60%"),
]


# 跳ねる図形（〇△□）。ロップ／コンパスマイルのブランド色で、トランポリンのように弾む。
def shapes(cls=""):
    return f'''<span class="shapes {cls}" aria-hidden="true">
<svg class="sh sh1" viewBox="0 0 40 40"><circle cx="20" cy="20" r="18" fill="#ef8a3c"/></svg>
<svg class="sh sh2" viewBox="0 0 40 40"><path d="M20 3 L37 35 L3 35 Z" fill="#2f8fc9" stroke="#2f8fc9" stroke-width="6" stroke-linejoin="round"/></svg>
<svg class="sh sh3" viewBox="0 0 40 40"><rect x="4" y="4" width="32" height="32" rx="8" fill="#ffc94a"/></svg>
<svg class="sh sh4" viewBox="0 0 40 40"><circle cx="20" cy="20" r="18" fill="#5bb57e"/></svg>
<svg class="sh sh5" viewBox="0 0 40 40"><path d="M20 3 L37 35 L3 35 Z" fill="#f2789f" stroke="#f2789f" stroke-width="6" stroke-linejoin="round"/></svg>
</span>'''


# 1文字ずつ跳ねる見出し
def bouncy(text, cls="bouncy"):
    return f'<span class="{cls}" aria-label="{esc(text)}">' + "".join(
        f'<span style="--i:{i}" aria-hidden="true">{esc(ch)}</span>' for i, ch in enumerate(text)) + "</span>"


# 写真が横に流れ続ける壁。原本は 800x600 なので高さ 240px（2x でも 480px）に抑えて粗くしない。
def photo_wall():
    keys = ["park", "kart", "star", "craft", "train"]
    items = "".join(f'<figure class="pw-item" style="--r:{r}deg">{act_img(k)}<figcaption>{ACT[k][2]}</figcaption></figure>'
                    for k, r in zip(keys, [-3, 2, -2, 3, -1]))
    return f'''<div class="pwall" aria-hidden="true"><div class="pwall-in">{items}{items}</div></div>'''


# スクロールで要素が現れる演出（IntersectionObserver）。「視差効果を減らす」設定では即表示。
REVEAL_JS = r'''
<script>
(function () {
  var sel = ".card,.col-card,.fun,.branch,.gallery figure,.job,.quick>div,.steps>div,.recruit-banner,.band,.docs,.spec,.intro-in,.split>*,.hero>*";
  var els = [].slice.call(document.querySelectorAll(sel));
  if (!("IntersectionObserver" in window) || (matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches)) return;
  els.forEach(function (el) {
    var i = 0, n = el; while ((n = n.previousElementSibling)) i++;
    el.classList.add("rv"); el.style.setProperty("--i", Math.min(i, 8));
  });
  var io = new IntersectionObserver(function (entries) {
    entries.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add("in"); io.unobserve(e.target); } });
  }, { rootMargin: "0px 0px -8% 0px", threshold: 0.12 });
  els.forEach(function (el) { io.observe(el); });
  // 念のための保険：何かの理由で監視が働かなくても 8 秒後には全部見える
  setTimeout(function () { els.forEach(function (el) { el.classList.add("in"); }); }, 8000);
})();
</script>'''


def hero_slider():
    n = len(HERO_SLIDES)
    slides = ""
    for i, (f, alt, catch, sub, pos) in enumerate(HERO_SLIDES):
        lazy = "" if i < 3 else ' loading="lazy"'
        slides += f'''
    <div class="hs-slide" role="group" aria-roledescription="slide" aria-label="{i+1} / {n}" data-i="{i}">
      <img src="/assets/photos/{f}?v={V}" alt="{alt}" style="object-position:{pos}"{lazy} decoding="async">
      <div class="hs-cap"><p class="hs-tag">PLAY · SENSE · SMILE</p><p class="hs-catch">{catch}</p><p class="hs-sub">{sub}</p></div>
    </div>'''
    dots = "".join(f'<button class="hs-dot" type="button" aria-label="{i+1}枚目へ" data-go="{i}"></button>' for i in range(n))
    return f'''
<section class="hs" aria-roledescription="carousel" aria-label="子どもたちの活動の様子">
  {shapes("hs-shapes")}
  <div class="hs-head">
    <p class="hs-kicker">練馬区・豊島区の放課後等デイサービス</p>
    <h1 class="hs-title">{bouncy("あそびきる！")}<span class="hs-title-sub">が、成長の土台になる。</span></h1>
  </div>
  <div class="hs-stage">{slides}
  </div>
  <div class="hs-bar">
    <button class="hs-prev" type="button" aria-label="前の写真">‹</button>
    <div class="hs-dots">{dots}</div>
    <span class="hs-count"><b>01</b> / {n:02d}</span>
    <button class="hs-next" type="button" aria-label="次の写真">›</button>
    <button class="hs-pause" type="button" aria-label="自動再生を一時停止" aria-pressed="false"><span></span></button>
  </div>
  <p class="hs-note">{FACE_NOTE}</p>
</section>
<script>
(function () {{
  var root = document.querySelector(".hs");
  if (!root) return;
  var slides = [].slice.call(root.querySelectorAll(".hs-slide"));
  var dots = [].slice.call(root.querySelectorAll(".hs-dot"));
  var count = root.querySelector(".hs-count b");
  var pauseBtn = root.querySelector(".hs-pause");
  var n = slides.length, cur = 0, timer = null;
  var reduce = window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches;
  var paused = reduce;
  function render() {{
    slides.forEach(function (el, i) {{
      var d = i - cur;
      if (d > n / 2) d -= n;
      if (d < -n / 2) d += n;
      el.style.setProperty("--d", d);
      el.classList.toggle("is-active", d === 0);
      el.classList.toggle("is-near", Math.abs(d) === 1);
      el.setAttribute("aria-hidden", d === 0 ? "false" : "true");
    }});
    dots.forEach(function (b, i) {{ b.classList.toggle("on", i === cur); b.setAttribute("aria-current", i === cur ? "true" : "false"); }});
    count.textContent = (cur + 1 < 10 ? "0" : "") + (cur + 1);
  }}
  function go(i) {{ cur = (i + n) % n; render(); restart(); }}
  function restart() {{
    clearInterval(timer);
    if (!paused && !document.hidden) timer = setInterval(function () {{ cur = (cur + 1) % n; render(); }}, 5200);
  }}
  root.querySelector(".hs-prev").addEventListener("click", function () {{ go(cur - 1); }});
  root.querySelector(".hs-next").addEventListener("click", function () {{ go(cur + 1); }});
  dots.forEach(function (b) {{ b.addEventListener("click", function () {{ go(+b.getAttribute("data-go")); }}); }});
  slides.forEach(function (el, i) {{ el.addEventListener("click", function () {{ if (i !== cur) go(i); }}); }});
  pauseBtn.addEventListener("click", function () {{
    paused = !paused;
    pauseBtn.setAttribute("aria-pressed", paused ? "true" : "false");
    pauseBtn.setAttribute("aria-label", paused ? "自動再生を再開" : "自動再生を一時停止");
    root.classList.toggle("paused", paused);
    restart();
  }});
  var x0 = null;
  root.addEventListener("touchstart", function (e) {{ x0 = e.touches[0].clientX; }}, {{ passive: true }});
  root.addEventListener("touchend", function (e) {{
    if (x0 === null) return;
    var dx = e.changedTouches[0].clientX - x0; x0 = null;
    if (Math.abs(dx) > 40) go(cur + (dx < 0 ? 1 : -1));
  }});
  document.addEventListener("visibilitychange", restart);
  if (paused) {{ root.classList.add("paused"); pauseBtn.setAttribute("aria-pressed", "true"); }}
  render(); restart();
}})();
</script>'''


def act_figure(key):
    f, alt, cap = ACT[key]
    return f'<figure><img src="/assets/photos/{f}?v={V}" alt="{alt}" loading="lazy" decoding="async"><figcaption>{cap}</figcaption></figure>'
BY_KEY = {p["key"]: p for p in FACILITIES}

# 求人ページと管理画面で共通の項目定義（順番＝表示順）。src/afterschool_recruit.js と合わせること。
RECRUIT_FIELDS = [
    ("type", "雇用形態"), ("salary", "給与・手当"), ("hours", "勤務時間"), ("holidays", "休日・休暇"),
    ("duties", "仕事内容"), ("requirements", "応募資格・歓迎"), ("benefits", "待遇・福利厚生"),
    ("process", "選考の流れ"),
]


def esc(s):
    return (str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;"))


def nl2br(s):
    return "<br>".join(esc(line) for line in str(s).split("\n"))


# =================================================================== 共通部品
def head(title, desc, path, extra_ld=None, og_image="compass-room-a.webp",
         robots="index,follow,max-image-preview:large"):
    # og:image はSNSで共有されたときに出る絵。施設ページではその施設の写真を渡すこと。
    ld = extra_ld or []
    ldtags = "".join(
        f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False, separators=(",",":"))}</script>'
        for x in ld)
    return f'''<!DOCTYPE html>
<html lang="ja">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="robots" content="{robots}">
<meta name="google-site-verification" content="GGR_eaakJpEhbyW9CRI4FER9Gov1ET9YTNrP6fPFnAI">
{GA4_TAG}
<link rel="canonical" href="{BASE}{path}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{SITE_NAME}">
<meta property="og:locale" content="ja_JP">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{BASE}{path}">
<meta property="og:image" content="{BASE}/assets/photos/{og_image}?v={V}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#fffdf8">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Zen+Maru+Gothic:wght@500;700;900&display=swap">
<link rel="stylesheet" href="/assets/site.css?v={V}">
{ldtags}
</head>
<body>'''


NAV_ITEMS = [("/", "ホーム"), ("/approach.html", "支援について"), ("/lopp.html", "ロップ"),
             ("/compass.html", "コンパスマイル"), ("/availability.html", "空き状況"),
             ("/recruit.html", "採用情報"), ("/column/", "コラム")]


def nav(active=""):
    cur = ' aria-current="page"'
    links = "".join(
        f'<a href="{h}"{cur if h == active else ""}{" class=hot" if h == "/recruit.html" else ""}>{t}</a>'
        for h, t in NAV_ITEMS)
    return f'''<header><div class="nav">
<a class="brand" href="/" aria-label="{SITE_NAME} ホームへ"><span class="brand-main">放課後等デイサービス</span><span class="brand-sub">ロップ・コンパスマイル｜トリオキャリア</span></a>
<nav class="links" aria-label="メインメニュー">{links}<a class="cta-top" href="/contact.html">見学・利用相談</a></nav>
</div></header>'''


def footer():
    fac = "".join(
        f'<li><b>{p["full"]}</b><br>〒{p["zip"]} {p["addr"]}<br>'
        f'<a href="tel:{p["tel"].replace("-", "")}">{p["tel"]}</a></li>' for p in FACILITIES)
    return f'''<footer><div class="wrap">
<div>
<strong>{SITE_NAME}</strong>
練馬区関町東（ロップ・武蔵関駅）と豊島区南長崎（コンパスマイル落合南長崎・落合南長崎駅）の2事業所で、小学生から高校生までのお子さまをお迎えしています。<br>
運営：トリオキャリア株式会社<br>東京都千代田区富士見2-14-38 富士見イースト511<br>
<a href="{CORP}" rel="noopener" target="_blank">会社サイト</a>／<a href="{HOIKU}/">保育園（トリオランド）</a>
</div>
<div>
<strong>事業所</strong>
<ul class="fac">{fac}</ul>
</div>
<div>
<strong>サイトマップ</strong>
<ul>
<li><a href="/">ホーム</a></li>
<li><a href="/approach.html">支援について</a></li>
<li><a href="/lopp.html">ロップ（練馬区関町東）</a></li>
<li><a href="/compass.html">コンパスマイル落合南長崎（豊島区）</a></li>
<li><a href="/availability.html">空き状況</a></li>
<li><a href="/recruit.html">採用情報（保育士・児童指導員）</a></li>
<li><a href="/column/">コラム（放課後等デイサービスで働く）</a></li>
<li><a href="/contact.html">見学・利用のご相談</a></li>
</ul>
</div>
</div><div class="copyright">© トリオキャリア株式会社</div></footer>
<div class="mobilebar"><a class="a" href="/contact.html">見学・利用相談</a><a class="b" href="/recruit.html">採用情報</a></div>
{REVEAL_JS}
</body></html>'''


def crumbs(items):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList",
            "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n,
                                 "item": BASE + u} for i, (n, u) in enumerate(items)]}


def facility_ld(p, url):
    return {
        "@context": "https://schema.org", "@type": "LocalBusiness",
        "name": p["full"], "url": BASE + url, "telephone": p["tel"],
        "parentOrganization": {"@type": "Organization", "name": "トリオキャリア株式会社"},
        "address": {"@type": "PostalAddress", "postalCode": p["zip"], "addressRegion": "東京都",
                    "addressLocality": p["ward"], "streetAddress": p["street"], "addressCountry": "JP"},
        "openingHours": p["hours_ld"],
        "image": BASE + "/assets/photos/" + p["photo"],
        "areaServed": p["ward"],
    }


ORG_LD = {
    "@context": "https://schema.org", "@type": "Organization",
    "name": SITE_NAME, "url": BASE,
    "parentOrganization": {"@type": "Organization", "name": "トリオキャリア株式会社", "url": CORP},
    "department": [
        {"@type": "LocalBusiness", "name": p["full"], "url": BASE + f"/{p['key']}.html", "telephone": p["tel"]}
        for p in FACILITIES
    ],
}


def job_ld(p, job):
    # 求人の構造化データ。給与の数値は自由記述なので入れない（未確認の数字を機械可読で出さない）。
    return {
        "@context": "https://schema.org", "@type": "JobPosting",
        "title": job["title"], "employmentType": job["type"],
        "description": job["duties"] + "\n" + job["requirements"],
        "datePosted": RECRUIT.get("updatedAt", "2026-09-18"),
        "hiringOrganization": {"@type": "Organization", "name": "トリオキャリア株式会社", "sameAs": CORP},
        "jobLocation": {"@type": "Place", "address": {
            "@type": "PostalAddress", "postalCode": p["zip"], "addressRegion": "東京都",
            "addressLocality": p["ward"], "streetAddress": p["street"], "addressCountry": "JP"}},
        "directApply": True,
    }


def cta(title, text, primary=("/contact.html", "見学・利用のご相談"), second=None):
    s = f'<a class="btn ghost" href="{second[0]}">{second[1]}</a>' if second else ""
    return f'''<section><div class="wrap"><div class="cta"><h2>{title}</h2><p>{text}</p>
<div class="actions"><a class="btn" href="{primary[0]}">{primary[1]}</a>{s}</div></div></div></section>'''


def spec_table(p):
    rows = [
        ("所在地", f'〒{p["zip"]}<br>{p["addr"]}<br><a href="{p["map"]}" rel="noopener" target="_blank">Googleマップで開く</a>'),
        ("電話番号", f'<a href="tel:{p["tel"].replace("-", "")}">{p["tel"]}</a>'),
        ("アクセス", "<br>".join(p["access"]) + f'<br><span class="muted">{p["near_stations"]}</span>'),
        ("対象", "小学生〜高校生（通所受給者証をお持ちの方）<br><span class=\"muted\">発達障害・知的障害・身体障害のあるお子さま</span>"),
        ("営業時間", p["open_hours"]),
        ("サービス提供時間", p["hours"]),
        ("休業日", p["holidays"]),
        ("送迎", p["pickup"]),
        ("定員・空き", p["capacity"]),
        ("主な支援", "／".join(p["supports"])),
        ("スタッフ", p["staff"]),
        ("費用", p["fee"]),
    ]
    body = "".join(f"<tr><th>{k}</th><td>{v}</td></tr>" for k, v in rows)
    return f'<div class="table-scroll"><table class="spec">{body}</table></div>'


def docs_list(p):
    items = "".join(
        f'<li><a href="/assets/docs/{f}" target="_blank" rel="noopener">{t}（PDF）</a></li>'
        for t, f in p["docs"])
    return f'''<div class="docs"><h3>公開資料</h3>
<p>支援プログラムと、事業所の自己評価・保護者評価の結果を公表しています。</p>
<ul>{items}</ul></div>'''


# 求人ページ・トップの募集バナーを、管理画面で保存した内容に差し替える。
# data-job / data-field の要素だけを書き換える。取得に失敗したら生成時の内容のまま。
RECRUIT_LIVE_JS = r'''
<script>
(function () {
  fetch("__API_RECRUIT__", { credentials: "omit" }).then(function (r) { return r.json(); }).then(function (d) {
    if (!d || !d.ok || !d.jobs) return;
    Object.keys(d.jobs).forEach(function (id) {
      var job = d.jobs[id];
      document.querySelectorAll('[data-job="' + id + '"][data-field]').forEach(function (el) {
        var v = job[el.getAttribute("data-field")] || "";
        el.textContent = v;
        var row = el.closest("tr");
        if (row) row.hidden = !v;
        var block = el.closest("[data-optional]");
        if (block) block.hidden = !v;
      });
      document.querySelectorAll('[data-job-card="' + id + '"]').forEach(function (el) {
        el.classList.toggle("closed", !job.open);
      });
    });
  }).catch(function () {});
})();
</script>'''


def recruit_live():
    return RECRUIT_LIVE_JS.replace("__API_RECRUIT__", API_RECRUIT)


def job_card(p, job):
    rows = "".join(
        f'<tr{"" if job.get(k) else " hidden"}><th>{label}</th><td class="pre" data-job="{p["key"]}" data-field="{k}">{esc(job.get(k, ""))}</td></tr>'
        for k, label in RECRUIT_FIELDS)
    appeal = job.get("appeal", "")
    return f'''
<article class="job{"" if job.get("open") else " closed"}" data-job-card="{p["key"]}" id="job-{p["key"]}">
  <div class="job-head">
    <img class="logo" src="/assets/photos/{p["logo"]}?v={V}" width="{p["logo_w"]}" height="{p["logo_h"]}" alt="{p["name"]} ロゴ" loading="lazy" decoding="async">
    <div>
      <div class="kicker">{p["full"]}</div>
      <h3 data-job="{p["key"]}" data-field="title">{esc(job["title"])}</h3>
      <div class="meta">{p["ward"]}{p["town"]}／{p["access"][0]}</div>
    </div>
    <span class="job-open">募集中</span><span class="job-closed">現在募集していません</span>
  </div>
  <div class="job-body">
    <div class="table-scroll"><table class="spec">{rows}</table></div>
    <div class="appeal" data-optional{"" if appeal else " hidden"}><b>職場からのひとこと</b><p class="pre" data-job="{p["key"]}" data-field="appeal">{esc(appeal)}</p></div>
    <div class="actions"><a class="btn accent" href="/contact.html?kind=recruit&facility={p["key"]}#form">この求人に応募・問い合わせる</a><a class="btn outline" href="/{p["key"]}.html">事業所を見る</a></div>
  </div>
</article>'''


def recruit_banner():
    items = "".join(
        f'<a href="/recruit.html#job-{p["key"]}" data-job-card="{p["key"]}">'
        f'<img class="rb-logo hop" src="/assets/photos/{p["logo"]}?v={V}" width="{p["logo_w"]}" height="{p["logo_h"]}" alt="{p["name"]} ロゴ" loading="lazy" decoding="async">'
        f'<span class="rb-txt"><span class="fac">{p["name"]}</span>'
        f'<b data-job="{p["key"]}" data-field="title">{esc(RECRUIT["jobs"][p["key"]]["title"])}</b>'
        f'<span class="job-open">募集中</span><span class="job-closed">募集停止中</span></span></a>'
        for p in FACILITIES)
    return f'''<section class="tight rb-wrap"><div class="wrap"><div class="recruit-banner">
  {shapes("rb-shapes")}
  <div class="rb-head"><span class="badge hot pulse">採用強化中</span><h2>{bouncy("一緒に遊ぶ")}仲間、<br>募集しています！</h2>
    <p class="rb-lead">この職場、楽しそう。そう思ったら、まず見学に来てください。</p></div>
  <div class="rb-jobs">{items}</div>
  <a class="btn navy wiggle" href="/recruit.html">採用情報を見る</a>
</div></div>
<div class="marquee marquee-recruit" aria-hidden="true"><div class="marquee-in">
  <span>保育士（正職員）募集</span><span>パート・アルバイト募集</span><span>未経験・ブランクOK</span><span>研修あり</span><span>理学療法士と学べる</span><span>遊びが仕事</span><span>見学歓迎</span>
  <span>保育士（正職員）募集</span><span>パート・アルバイト募集</span><span>未経験・ブランクOK</span><span>研修あり</span><span>理学療法士と学べる</span><span>遊びが仕事</span><span>見学歓迎</span>
</div></div>
{photo_wall()}
</section>'''


# ------------------------------------------------------------------ 問い合わせフォーム
# 送信先の実アドレスはこのコードに書かない（リポジトリは公開）。
# 種別（利用／採用）と施設の選択から宛先の記号を決め、Worker が Make 経由で各事業所へ転送する。
FORM_JS = r'''
<script>
(function () {
  var form = document.getElementById("inquiry-form");
  if (!form) return;
  var status = form.querySelector(".form-status");
  var button = form.querySelector("button[type=submit]");
  var kind = form.querySelector("[name=kind]");
  var facility = form.querySelector("[name=facility]");
  var anyOpt = facility.querySelector("option[value=any]");
  var useOnly = form.querySelectorAll(".use-only");
  var recruitOnly = form.querySelectorAll(".recruit-only");
  var LABELS = { grade: "学年", school: "学校名", area: "お住まい（町名）", tel: "電話番号", facility: "希望施設",
    jobType: "希望職種", age: "年齢", gender: "性別", experience: "経験年数", license: "保有資格", employment: "希望する雇用形態" };
  var MESSAGES = {
    NAME_REQUIRED: "お名前をご記入ください。",
    CONTACT_REQUIRED: "電話番号をご記入ください。",
    INVALID_EMAIL: "メールアドレスの形式をご確認ください。",
    MESSAGE_REQUIRED: "ご相談内容をご記入ください。",
    INVALID_DESTINATION: "希望施設を選択してください。",
    TOO_MANY_REQUESTS: "送信が続いています。しばらく時間をおいてからお試しください。"
  };
  var FALLBACK = "送信できませんでした。恐れ入りますが、お電話でご連絡ください。 __TEL__";
  function show(text, cls) { status.textContent = text; status.className = "form-status " + cls; }
  function setRequired(nodes, on) {
    for (var i = 0; i < nodes.length; i++) {
      nodes[i].hidden = !on;
      nodes[i].querySelectorAll("input,select,textarea").forEach(function (el) { el.required = on && el.hasAttribute("data-req"); });
    }
  }
  function syncKind() {
    var recruit = kind.value === "recruit";
    setRequired(useOnly, !recruit);
    setRequired(recruitOnly, recruit);
    anyOpt.hidden = !recruit;
    if (!recruit && facility.value === "any") facility.value = "";
    form.querySelector("[name=message]").placeholder = recruit
      ? "例：平日の午後に週3日勤務を希望します。見学もしたいです。"
      : "例：見学を希望します。受給者証は申請中です。";
  }
  kind.addEventListener("change", syncKind);
  syncKind();
  form.addEventListener("submit", function (event) {
    event.preventDefault();
    var data = {};
    new FormData(form).forEach(function (value, key) { data[key] = String(value).trim(); });
    var recruit = data.kind === "recruit";
    // GA4：送る値は決まったコードだけ（入力内容は送らない）。tools/trio_ga4.py
    var gaType = recruit ? "afterschool_recruit" : "afterschool_use";
    var gaFacility = /^(lopp|compass|any)$/.test(data.facility || "") ? data.facility : "none";
    var required = recruit ? ["facility", "jobType", "age", "gender", "experience", "license", "employment", "tel"]
                           : ["facility", "grade", "school", "area", "tel"];
    for (var i = 0; i < required.length; i++) {
      if (!data[required[i]]) { show("「" + LABELS[required[i]] + "」は必須です。", "error"); return; }
    }
    if (!data.name) { show(MESSAGES.NAME_REQUIRED, "error"); return; }
    if (!data.agree) { show("個人情報の取り扱いへの同意をご確認ください。", "error"); return; }
    if (recruit) {
      data.destination = "afterschool_recruit";
    } else {
      if (data.facility !== "lopp" && data.facility !== "compass") { show(MESSAGES.INVALID_DESTINATION, "error"); return; }
      data.destination = data.facility;
      delete data.facility;
      ["jobType", "age", "gender", "experience", "license", "employment"].forEach(function (k) { delete data[k]; });
    }
    if (recruit) { ["grade", "school", "area"].forEach(function (k) { delete data[k]; }); }
    delete data.kind; delete data.agree;
    button.disabled = true;
    show("送信しています…", "sending");
    fetch("__API__", {
      method: "POST",
      headers: { "content-type": "application/json" },
      body: JSON.stringify(data)
    }).then(function (response) {
      return response.json().then(function (body) { return { response: response, body: body }; });
    }).then(function (result) {
      if (result.response.ok && result.body.ok) {
        window.trioTrack("inquiry_submit_success", { form_type: gaType, facility: gaFacility });
        form.reset(); syncKind();
        show("送信しました。担当者より折り返しご連絡いたします。", "done");
        return;
      }
      window.trioTrack("inquiry_submit_error", { form_type: gaType,
        error_code: /^[A-Z_]{2,40}$/.test(String(result.body.error || "")) ? result.body.error : "unknown" });
      var msg = MESSAGES[result.body.error];
      if (result.body.error === "FIELD_REQUIRED") msg = "「" + (LABELS[result.body.field] || result.body.field) + "」は必須です。";
      show(msg || FALLBACK, "error");
      button.disabled = false;
    }).catch(function () {
      window.trioTrack("inquiry_submit_error", { form_type: gaType, error_code: "network" });
      show(FALLBACK, "error");
      button.disabled = false;
    });
  });
  // URL の ?facility=lopp / ?kind=recruit で初期選択（施設ページ・求人ページからの導線）
  var q = new URLSearchParams(location.search);
  if (q.get("kind") === "recruit") { kind.value = "recruit"; syncKind(); }
  if (q.get("facility")) facility.value = q.get("facility");
})();
</script>'''


def inquiry_form(default_kind="use"):
    tel_note = "／".join(f'{p["name"]} {p["tel"]}' for p in FACILITIES)
    js = FORM_JS.replace("__API__", API).replace("__TEL__", tel_note)
    sel = lambda v, cur: ' selected' if v == cur else ''
    opts = lambda values: "".join(f'<option value="{esc(v)}">{esc(v)}</option>' for v in values)
    return f'''
<section id="form"><div class="wrap">
  <div class="kicker">CONTACT</div>
  <h2>見学・利用のご相談／採用のお問い合わせ</h2>
  <p class="lead">下のフォームからお送りください。利用のご相談はご希望の事業所に、採用のお問い合わせは採用担当に直接届きます。お電話でも承っています。</p>
  <form class="inquiry" id="inquiry-form" data-ga-form="afterschool" novalidate>
    <div class="row">
      <div class="field"><label for="f-kind">お問い合わせの種別 <span class="req">必須</span></label>
        <select id="f-kind" name="kind" required>
          <option value="use"{sel("use", default_kind)}>利用・見学のご相談</option>
          <option value="recruit"{sel("recruit", default_kind)}>求人・採用について</option>
        </select></div>
      <div class="field"><label for="f-facility">希望施設 <span class="req">必須</span></label>
        <select id="f-facility" name="facility" required>
          <option value="">選択してください</option>
          <option value="lopp">ロップ（練馬区関町東・武蔵関駅）</option>
          <option value="compass">コンパスマイル落合南長崎（豊島区）</option>
          <option value="any" hidden>どちらでも／相談したい</option>
        </select></div>
    </div>
    <div class="field"><label for="f-name">お名前 <span class="req">必須</span></label>
      <input id="f-name" name="name" required autocomplete="name"></div>
    <div class="row">
      <div class="field"><label for="f-tel">電話番号 <span class="req">必須</span></label>
        <input id="f-tel" name="tel" type="tel" autocomplete="tel" inputmode="tel" required></div>
      <div class="field"><label for="f-email">メールアドレス（任意）</label>
        <input id="f-email" name="email" type="email" autocomplete="email" inputmode="email"></div>
    </div>

    <div class="row use-only">
      <div class="field"><label for="f-grade">お子さまの学年 <span class="req">必須</span></label>
        <input id="f-grade" name="grade" data-req placeholder="例：小学3年生 / 来年度 小1"></div>
      <div class="field"><label for="f-school">学校名 <span class="req">必須</span></label>
        <input id="f-school" name="school" data-req placeholder="例：○○小学校"></div>
    </div>
    <div class="use-only">
      <div class="field"><label for="f-area">お住まい（町名まで） <span class="req">必須</span></label>
        <input id="f-area" name="area" data-req placeholder="例：練馬区関町北 / 豊島区南長崎"></div>
      <p class="hint">送迎の可否を確認するために伺います。番地までは不要です。</p>
    </div>

    <div class="row recruit-only" hidden>
      <div class="field"><label for="f-jobtype">希望職種 <span class="req">必須</span></label>
        <select id="f-jobtype" name="jobType" data-req><option value="">選択してください</option>{opts(["保育士", "児童指導員", "指導員（資格不問）", "その他・相談したい"])}</select></div>
      <div class="field"><label for="f-employment">希望する雇用形態 <span class="req">必須</span></label>
        <select id="f-employment" name="employment" data-req><option value="">選択してください</option>{opts(["正職員", "パート・アルバイト", "どちらでも"])}</select></div>
    </div>
    <div class="row recruit-only" hidden>
      <div class="field"><label for="f-age">年齢 <span class="req">必須</span></label>
        <input id="f-age" name="age" data-req type="number" inputmode="numeric" min="15" max="99" placeholder="例：32"></div>
      <div class="field"><label for="f-gender">性別 <span class="req">必須</span></label>
        <select id="f-gender" name="gender" data-req><option value="">選択してください</option>{opts(["女性", "男性", "その他・回答しない"])}</select></div>
    </div>
    <div class="row recruit-only" hidden>
      <div class="field"><label for="f-experience">経験年数（児童福祉・保育・療育） <span class="req">必須</span></label>
        <select id="f-experience" name="experience" data-req><option value="">選択してください</option>{opts(["未経験", "1年未満", "1〜3年", "3〜5年", "5〜10年", "10年以上"])}</select></div>
      <div class="field"><label for="f-license">保有資格 <span class="req">必須</span></label>
        <input id="f-license" name="license" data-req placeholder="例：保育士 ／ 児童指導員任用資格 ／ 無し"></div>
    </div>

    <div class="field"><label for="f-message">ご相談内容・補足（任意）</label>
      <textarea id="f-message" name="message" rows="5"></textarea></div>
    <div class="hp" aria-hidden="true"><label>会社名（入力しないでください）
      <input name="company" tabindex="-1" autocomplete="off"></label></div>
    <label class="agree"><input type="checkbox" name="agree" value="1" required>
      ご入力いただいた内容は、お問い合わせへの対応と見学・利用・採用のご案内にのみ使用します。この取り扱いに同意して送信します。</label>
    <button class="btn accent" type="submit">この内容で送信する</button>
    <p class="form-status" role="status" aria-live="polite"></p>
  </form>
</div></section>{js}'''


# =================================================================== ページ
APPROACH_ITEMS = [
    ("感覚特性に寄り添う",
     "触覚・前庭覚・固有受容覚など、お子さま一人ひとりの感覚の受け取り方はちがいます。「苦手」を無理に克服させるのではなく、安心して過ごせる環境と遊びを通して、感覚を心地よく整えていきます。"),
    ("専門性を学び続ける",
     "感覚統合・ポリヴェーガル理論・原始反射といった考え方を土台に、職員が学び合いながら支援の質を高めています。目の前の行動だけを見るのではなく、その背景にある理由を考えて関わります。"),
    ("「好き」「楽しい」を増やす",
     "夢中になれる遊びの中で、身体の使い方・人との関わり・気持ちの切り替えが自然と育ちます。小さな「できた」を自信と次の挑戦へつなげます。"),
]


def page_index():
    ld = [ORG_LD, {
        "@context": "https://schema.org", "@type": "WebSite", "name": SITE_NAME, "url": BASE}]
    approach = "".join(
        f'<div class="card"><span class="num">{i+1}</span><h3>{t}</h3><p>{d}</p></div>'
        for i, (t, d) in enumerate(APPROACH_ITEMS))
    fac_cards = ""
    for p in FACILITIES:
        fac_cards += f'''
<article class="branch">
  <a href="/{p["key"]}.html"><img src="/assets/photos/{p["photo"]}?v={V}" alt="{p["photo_alt"]}" loading="lazy" decoding="async"></a>
  <div class="content">
    <img class="logo hop" src="/assets/photos/{p["logo"]}?v={V}" width="{p["logo_w"]}" height="{p["logo_h"]}" alt="{p["name"]} ロゴ" loading="lazy" decoding="async">
    <h3>{p["name"]}</h3>
    <div class="meta">{p["access"][0]}</div>
    <ul>
      <li>〒{p["zip"]} {p["addr"]}</li>
      <li>サービス提供時間 {p["hours"]}</li>
      <li>送迎：{p["pickup"]}</li>
      <li>主な支援：{"／".join(p["supports"])}</li>
    </ul>
    <div class="btnrow"><a class="btn sm accent" href="/{p["key"]}.html">施設の詳細</a><a class="btn sm outline" href="/contact.html?facility={p["key"]}#form">見学・利用を相談する</a><a class="btn sm outline" href="tel:{p["tel"].replace("-", "")}">{p["tel"]}</a></div>
  </div>
</article>'''
    return head(
        f"{SITE_NAME}｜ロップ（練馬区関町東・武蔵関駅）・コンパスマイル落合南長崎（豊島区）",
        "遊びきる時間が、成長の土台になる。感覚特性に寄り添い「好き」「楽しい」から育つ力を支える放課後等デイサービス。練馬区関町東・武蔵関駅徒歩3分のロップ、豊島区南長崎・落合南長崎駅徒歩5分のコンパスマイル落合南長崎。小学生〜高校生、送迎あり。保育士・児童指導員も募集中。",
        "/", ld) + nav("/") + f'''
<main>
{hero_slider()}

<section class="intro"><div class="wrap intro-in">
  <div class="badge">小学生〜高校生／両施設とも送迎あり</div>
  <h2 class="intro-h">練馬区・豊島区の放課後等デイサービス<br><span class="h1-sub">ロップ／コンパスマイル落合南長崎</span></h2>
  <p class="lead">一人ひとりの個性と感覚特性に寄り添い、「好き」「楽しい」から育つ力を支える放課後等デイサービスです。練馬区関町東（ロップ・武蔵関駅）と豊島区南長崎（コンパスマイル落合南長崎・落合南長崎駅）の2事業所で、小学生から高校生までのお子さまをお迎えしています。</p>
  <div class="actions"><a class="btn accent" href="/contact.html">見学・利用のご相談</a><a class="btn outline" href="/approach.html">支援の考え方を見る</a></div>
</div></section>

<div class="marquee" aria-hidden="true"><div class="marquee-in">
  <span>あそぶ</span><span>かんじる</span><span>できた！</span><span>すき</span><span>わらう</span><span>ちょうせん</span><span>なかま</span>
  <span>あそぶ</span><span>かんじる</span><span>できた！</span><span>すき</span><span>わらう</span><span>ちょうせん</span><span>なかま</span>
</div></div>

{recruit_banner()}

<section class="tight"><div class="wrap quick">
  <div><b>小学生〜高校生</b>通所受給者証をお持ちのお子さまを受け入れています</div>
  <div><b>両施設とも送迎あり</b>学校やご自宅への送迎に対応します（地域は要相談）</div>
  <div><b>遊び中心の発達支援</b>感覚統合・運動遊びを土台にした支援</div>
  <div><b>2事業所</b>練馬区関町東（ロップ）／豊島区南長崎（コンパスマイル）</div>
</div></section>

<section><div class="wrap"><div class="band">
  <div class="kicker">OUR APPROACH</div>
  <h2>遊びを中心に、発達の土台へアプローチ</h2>
  <div class="band-tags"><span>感覚を育てる</span><span>できたを増やす</span><span>好きに出会う</span></div>
  <p class="lead">目の前の行動だけを見るのではなく、その背景にある感覚の受け取り方や気持ちに目を向けます。夢中になれる遊びの中で身体と心を育て、小さな「できた」を自信と次の挑戦へつなげます。</p>
  <div class="cards">{approach}</div>
  <div class="actions"><a class="btn outline" href="/approach.html">支援についてくわしく</a></div>
</div></div></section>

<section><div class="wrap">
  <div class="kicker">ACTIVITIES</div>
  <h2>子どもたちと過ごす、毎日の時間</h2>
  <p class="lead">室内での感覚遊びだけでなく、公園や季節の行事、電車でのおでかけなど、外に出る活動も大切にしています。職員も一緒に遊び、一緒に笑いながら、お子さまの「楽しい」を増やしていきます。</p>
  <div class="fun-grid">
    <div class="fun c1"><span class="fun-ico">🌳</span><b>公園あそび</b><p>芝生をかけ回り、寝転んで、からだ全部で遊びます。</p></div>
    <div class="fun c2"><span class="fun-ico">🎋</span><b>季節の行事</b><p>お花見・七夕・水遊び・芋ほり・いちご狩りなど。</p></div>
    <div class="fun c3"><span class="fun-ico">✂️</span><b>工作・制作</b><p>職員と一緒に、つくる楽しさと「できた！」を。</p></div>
    <div class="fun c4"><span class="fun-ico">🚃</span><b>おでかけ</b><p>電車に乗って、まちのルールも自然に学びます。</p></div>
  </div>
</div></section>

<section><div class="wrap">
  <div class="kicker">FACILITIES</div>
  <h2>事業所のご案内</h2>
  <p class="lead">どちらの事業所も、まずは見学からどうぞ。お子さまの様子やご希望を伺いながら、利用の流れをご案内します。</p>
  <div class="branch-grid">{fac_cards}</div>
</div></section>

<section class="tight"><div class="wrap split">
  <div>
    <div class="kicker">RECRUIT</div>
    <h2>一緒に遊び、一緒に育つ。</h2>
    <p>遊びの中にある成長を、支える仕事です。ロップ（練馬区）では保育士の正職員を、コンパスマイル落合南長崎（豊島区）ではパート・アルバイトの児童指導員・保育士・指導員を募集しています。療育が未経験の方も、研修と先輩職員のサポートがあります。</p>
    <div class="actions"><a class="btn navy" href="/recruit.html">採用情報を見る</a><a class="btn outline" href="/contact.html?kind=recruit">応募・問い合わせ</a></div>
  </div>
  <div class="imgcol"><img src="/assets/photos/compass-room-b.webp?v={V}" alt="コンパスマイル落合南長崎の活動室。天井の高い広い空間" loading="lazy" decoding="async"></div>
</div></section>

<section class="tight"><div class="wrap">
  <div class="kicker">COLUMN</div>
  <h2>放課後等デイサービスで働く人のためのコラム</h2>
  <p class="lead">仕事の中身、資格の要件、保育士からの転職、未経験からの始め方。求職者の方に向けて書いています。</p>
  <div class="col-grid">{"".join(article_card(a, i) for i, a in enumerate(ARTICLES[:3]))}</div>
  <p><a class="btn outline" href="/column/">コラムをもっと読む</a></p>
</div></section>
</main>
{cta("まずは見学から、お気軽に。", "受給者証の申請がこれからの方も、ご相談いただけます。空き状況や送迎の範囲もお問い合わせください。", second=("/availability.html", "空き状況を見る"))}
{recruit_live()}
''' + footer()


def page_approach():
    ld = [crumbs([("ホーム", "/"), ("支援について", "/approach.html")])]
    items = "".join(
        f'<div class="card"><span class="num">{i+1}</span><h3>{t}</h3><p>{d}</p></div>'
        for i, (t, d) in enumerate(APPROACH_ITEMS))
    return head(
        f"遊び中心の発達支援｜感覚統合・運動遊びを土台に（練馬区・豊島区）｜{SITE_NAME}",
        "感覚特性に寄り添い、遊びを中心に発達の土台へアプローチする放課後等デイサービスの支援の考え方。感覚統合療法・遊戯療法・運動療法・集団療育・個別療育。練馬区関町東のロップ、豊島区南長崎のコンパスマイル落合南長崎。",
        "/approach.html", ld, og_image="lopp-room.webp") + nav("/approach.html") + f'''
<main>
<section class="hero-wrap"><div class="wrap hero single">
  <div class="kicker">OUR APPROACH</div>
  <h1>遊びを中心に、発達の土台へアプローチ</h1>
  <p class="lead">目の前の行動だけを見るのではなく、その背景にある感覚の受け取り方や気持ちに目を向けます。夢中になれる遊びの中で身体と心を育て、小さな「できた」を自信と次の挑戦へつなげます。</p>
</div></section>

<section class="tight"><div class="wrap"><div class="cards">{items}</div></div></section>

<section><div class="wrap split">
  <div class="imgcol"><img src="/assets/photos/lopp-room.webp?v={V}" alt="ロップの室内。トランポリン、バランスボール、ハンモックなど感覚遊びの道具" loading="lazy" decoding="async"></div>
  <div>
    <div class="kicker">SENSORY PLAY</div>
    <h2>身体を思いきり使う遊びから</h2>
    <p>トランポリンで跳ぶ、ハンモックで揺れる、ボールプールに沈む。こうした遊びは、前庭覚や固有受容覚といった「身体の感覚」を心地よく整え、姿勢や集中、気持ちの落ち着きにつながります。</p>
    <p>机上のプリント課題やソーシャルスキルトレーニングは行いません。お子さまが自分で選び、夢中になれることを大切にし、職員はその遊びに一緒に入りながら、無理のない範囲で少しずつ挑戦の幅を広げていきます。</p>
  </div>
</div></section>

<section class="tight"><div class="wrap split">
  <div>
    <div class="kicker">OUTINGS</div>
    <h2>外に出て、いろいろな体験を</h2>
    <p>公園の芝生を走り回ったり、ゴーカートに挑戦したり、電車に乗っておでかけしたり。外での活動は、身体を大きく使う機会であると同時に、順番を待つ・ルールを守る・公共の場で過ごすといった経験を自然に重ねる場にもなります。</p>
    <p>お花見や七夕、水遊びなど季節の行事も、子どもたちと一緒に楽しんでいます。</p>
    <p class="note">{FACE_NOTE}</p>
  </div>
  <div class="imgcol">{act_img("train")}</div>
</div></section>

<section><div class="wrap">
  <div class="kicker">SUPPORT</div>
  <h2>主な支援内容</h2>
  <div class="cards two">
    <div class="card"><h3>感覚統合療法・運動遊び</h3><p>身体の感覚を整える遊びを通して、姿勢・運動の協調・注意の切り替えを育てます。</p></div>
    <div class="card"><h3>遊戯療法・個別療育</h3><p>お子さまの興味に沿った遊びの中で、コミュニケーションや気持ちの表現を支えます。</p></div>
    <div class="card"><h3>集団療育・集団活動</h3><p>少人数の活動で、順番を待つ・ルールを共有する・友だちと協力する経験を重ねます。</p></div>
    <div class="card"><h3>預かり支援・送迎・外出</h3><p>放課後や学校休業日に安心して過ごせる居場所として、学校・ご自宅への送迎に対応します。公園遊びや季節の行事など、外に出る活動も大切にしています。</p></div>
  </div>
  <p class="note">支援内容は事業所によって異なります。くわしくは <a href="/lopp.html">ロップ</a>・<a href="/compass.html">コンパスマイル落合南長崎</a> の各ページと、公開している支援プログラム（PDF）をご覧ください。</p>
</div></section>
</main>
{cta("お子さまに合う過ごし方を、一緒に考えます。", "見学では、実際の活動の様子をご覧いただけます。ご家庭でのご様子もお聞かせください。")}
''' + footer()


def page_facility(p, path, gallery, intro, about, active):
    ld = [facility_ld(p, path), crumbs([("ホーム", "/"), (p["name"], path)])]
    other = COMPASS if p is LOPP else LOPP
    job = RECRUIT["jobs"][p["key"]]
    gal = "".join(
        f'<figure><img src="/assets/photos/{f}?v={V}" alt="{alt}" loading="lazy" decoding="async"><figcaption>{cap}</figcaption></figure>'
        for f, alt, cap in gallery)
    about_html = "".join(f"<p>{para}</p>" for para in about)
    # 施設ページの先頭相談CTAを直接フォームへ案内する（コンパスマイル・ロップ）。
    # facility はフォーム既存JSが初期選択する。必須項目・送信先は変更しない。
    consult_label = "コンパスマイルの見学・空き状況を相談する" if p is COMPASS else "見学・利用のご相談"
    consult_anchor = "#form"
    return head(
        f"{p['full']}（{p['ward']}{p['town']}・{p['station']}駅）｜{SITE_NAME}",
        f"{p['full']}。{p['access'][0]}。〒{p['zip']} {p['addr']}。サービス提供時間 {p['hours']}。送迎{p['pickup']}。小学生〜高校生。見学・利用のご相談はお電話（{p['tel']}）またはフォームから。",
        path, ld, og_image=p["photo"]) + nav(active) + f'''
<main>
<section class="hero-wrap"><div class="wrap hero">
  <div>
    <div class="badge">{p["ward"]}{p["town"]}／{p["station"]}駅 {p["access"][0].split("徒歩")[1].split("（")[0]}</div>
    <img class="page-logo" src="/assets/photos/{p["logo"]}?v={V}" width="{p["logo_w"]}" height="{p["logo_h"]}" alt="{p["name"]} ロゴ" decoding="async">
    <h1>{p["full"]}</h1>
    <p class="lead">{intro}</p>
    <div class="actions"><a class="btn accent" href="/contact.html?facility={p["key"]}{consult_anchor}">{consult_label}</a><a class="btn outline" href="tel:{p["tel"].replace("-", "")}">{p["tel"]}</a></div>
  </div>
  <div class="hero-media"><figure><img src="/assets/photos/{p["photo"]}?v={V}" alt="{p["photo_alt"]}" decoding="async"><figcaption>{p["name"]} 入口</figcaption></figure></div>
</div></section>

<section class="tight"><div class="wrap">
  <div class="kicker">ABOUT</div>
  <h2>{p["name"]}について</h2>
  <div class="prose">{about_html}</div>
</div></section>

<section class="tight"><div class="wrap">
  <div class="kicker">INFORMATION</div>
  <h2>施設概要</h2>
  {spec_table(p)}
  <p class="note">{p["pickup_note"]}</p>
</div></section>

<section><div class="wrap">
  <div class="kicker">PHOTOS</div>
  <h2>{"施設と活動の様子" if p is LOPP else "施設の様子"}</h2>
  <div class="gallery">{gal}</div>
  {f'<p class="note">{FACE_NOTE}</p>' if any(f.startswith("lopp-act-") for f, _, _ in gallery) else ""}
</div></section>

<section class="tight"><div class="wrap">{docs_list(p)}</div></section>

<section class="tight"><div class="wrap">
  <div class="kicker">FLOW</div>
  <h2>利用までの流れ</h2>
  <div class="steps">
    <div><b>お問い合わせ</b><p>フォームまたはお電話で。空き状況と送迎の範囲をお伝えします。</p></div>
    <div><b>見学・面談</b><p>お子さまと一緒に施設をご覧ください。ご家庭でのご様子も伺います。</p></div>
    <div><b>受給者証の手続き</b><p>お住まいの区市町村で通所受給者証を申請します。申請中の方もご相談ください。</p></div>
    <div><b>契約・利用開始</b><p>個別支援計画を作成し、利用を開始します。</p></div>
  </div>
  <p class="note">もう一つの事業所：<a href="/{other["key"]}.html">{other["full"]}（{other["ward"]}{other["town"]}・{other["station"]}駅）</a></p>
</div></section>

<section class="tight"><div class="wrap"><div class="recruit-banner small" data-job-card="{p["key"]}">
  <div class="rb-head"><span class="badge hot">スタッフ募集</span><h2>{p["name"]}で働く：<span data-job="{p["key"]}" data-field="title">{esc(job["title"])}</span></h2></div>
  <p>{p["job_label"]}。くわしい条件は採用情報のページをご覧ください。</p>
  <div class="actions"><a class="btn navy" href="/recruit.html#job-{p["key"]}">採用情報を見る</a><a class="btn outline" href="/contact.html?kind=recruit&facility={p["key"]}">応募・問い合わせ</a></div>
</div></div></section>
</main>
{cta(f"{p['name']}の見学を受け付けています。", "お子さまの学年やお住まいの町名をお知らせいただくと、送迎の可否を含めてご案内できます。", primary=(f"/contact.html?facility={p['key']}", "見学・利用のご相談"))}
{recruit_live()}
''' + footer()


def page_availability():
    ld = [crumbs([("ホーム", "/"), ("空き状況", "/availability.html")])]
    rows = "".join(
        f'<tr><th>{p["full"]}<br><span class="muted">{p["ward"]}{p["town"]}・{p["station"]}駅</span></th><td>{p["capacity"]}<br><a href="tel:{p["tel"].replace("-", "")}">{p["tel"]}</a>（営業時間 {p["open_hours"]}）</td></tr>'
        for p in FACILITIES)
    return head(
        f"練馬区・豊島区の空き状況｜{SITE_NAME}",
        "ロップ（練馬区関町東・武蔵関駅）・コンパスマイル落合南長崎（豊島区南長崎）の空き状況のご案内。曜日によって空きが異なります。最新の状況はお電話またはフォームでお問い合わせください。",
        "/availability.html", ld) + nav("/availability.html") + f'''
<main>
<section class="hero-wrap"><div class="wrap hero single">
  <div class="kicker">AVAILABILITY</div>
  <h1>空き状況</h1>
  <p class="lead">曜日や時間帯によって空きの状況が異なります。最新の状況は各事業所にお問い合わせください。受給者証の申請がこれからの方も、先に見学・ご相談いただけます。</p>
</div></section>
<section class="tight"><div class="wrap">
  <div class="table-scroll"><table class="spec">{rows}</table></div>
  <p class="note">送迎は地域によって対応できない場合があります。お住まいの町名をお知らせください。</p>
</div></section>
</main>
{cta("希望施設を選んで、空き状況・見学を相談する", "最新の空き状況と送迎の対応範囲は施設ごとに異なります。希望施設を選ぶと相談フォームに進みます。", primary=("/contact.html?facility=lopp#form", "ロップの見学・空き状況を相談"), second=("/contact.html?facility=compass#form", "コンパスマイルの見学・空き状況を相談"))}
''' + footer()


def page_recruit():
    ld = [crumbs([("ホーム", "/"), ("採用情報", "/recruit.html")])]
    ld += [job_ld(p, RECRUIT["jobs"][p["key"]]) for p in FACILITIES if RECRUIT["jobs"][p["key"]].get("open")]
    cards = "".join(job_card(p, RECRUIT["jobs"][p["key"]]) for p in FACILITIES)
    return head(
        f"採用情報｜保育士（正職員）・児童指導員・指導員（パート・アルバイト）募集｜{SITE_NAME}",
        "放課後等デイサービス ロップ（練馬区関町東・武蔵関駅徒歩3分）で保育士の正職員、コンパスマイル落合南長崎（豊島区・落合南長崎駅徒歩5分）でパート・アルバイトの児童指導員・保育士・指導員を募集。遊びの中にある成長を支える仕事です。",
        "/recruit.html", ld, og_image="lopp-act-star.webp") + nav("/recruit.html") + f'''
<main>
<section class="hero-wrap"><div class="wrap hero">
  <div>
    <div class="badge hot pulse">採用強化中</div>
    <h1>{bouncy("一緒に遊び、")}<br>{bouncy("一緒に育つ。")}</h1>
    <p class="lead">遊びの中にある成長を、支える仕事です。お子さまが夢中になれる時間をつくり、小さな「できた」を一緒に喜ぶ。ロップ（練馬区関町東）では保育士の正職員を、コンパスマイル落合南長崎（豊島区）ではパート・アルバイトのスタッフを募集しています。</p>
    <div class="actions"><a class="btn accent wiggle" href="#jobs">募集中の求人を見る</a><a class="btn outline" href="/contact.html?kind=recruit#form">応募・問い合わせ</a></div>
  </div>
  <div class="hero-media fan" aria-label="ロップの職員と子どもたち（お子さまのお顔はスタンプで隠しています）">
    <figure class="fan-item f1">{act_img("kart", lazy=False)}</figure>
    <figure class="fan-item f2">{act_img("star", lazy=False)}</figure>
    <figure class="fan-item f3">{act_img("craft", lazy=False)}</figure>
  </div>
</div></section>

<section class="tight" id="jobs"><div class="wrap">
  <div class="kicker">JOBS</div>
  <h2>募集中の求人</h2>
  <div class="jobs">{cards}</div>
</div></section>

{photo_wall()}
<section><div class="wrap">
  <div class="kicker">WORK</div>
  <h2>こんな方と働きたい</h2>
  <div class="cards">
    <div class="card"><h3>子どもと本気で遊べる</h3><p>トランポリンで一緒に跳び、公園で思いきり走る。遊びの中に支援があると考えています。</p></div>
    <div class="card"><h3>行動の背景を考えられる</h3><p>「困った行動」の裏にある感覚や気持ちに目を向け、職員同士で話し合いながら関わり方を考えます。</p></div>
    <div class="card"><h3>学び続けたい</h3><p>感覚統合・ポリヴェーガル理論・原始反射といった考え方を、理学療法士などの専門職と一緒に現場で学べます。</p></div>
  </div>
  <div class="gallery">{act_figure("craft")}{act_figure("park")}{act_figure("kart")}</div>
</div></section>

<section class="tight"><div class="wrap">
  <div class="kicker">FLOW</div>
  <h2>応募から採用まで</h2>
  <div class="steps">
    <div><b>お問い合わせ</b><p>下のフォームから。希望する事業所・職種と勤務できる曜日をお書きください。</p></div>
    <div><b>見学・面接</b><p>実際の活動を見ていただいたうえで、働き方をご相談します。</p></div>
    <div><b>採用</b><p>勤務開始日を決めて、先輩職員と一緒に業務に入ります。</p></div>
    <div><b>研修・OJT</b><p>お子さまとの関わり方や記録の書き方を、現場で少しずつ覚えていきます。</p></div>
  </div>
</div></section>
</main>
{inquiry_form(default_kind="recruit")}
{recruit_live()}
''' + footer()


def page_contact():
    ld = [crumbs([("ホーム", "/"), ("見学・利用のご相談", "/contact.html")])]
    tels = "".join(
        f'<div><b>{p["full"]}</b><a href="tel:{p["tel"].replace("-", "")}">{p["tel"]}</a><br><span class="muted">営業時間 {p["open_hours"]}</span></div>'
        for p in FACILITIES)
    return head(
        f"見学・利用のご相談｜{SITE_NAME}",
        "放課後等デイサービス ロップ（練馬区関町東）・コンパスマイル落合南長崎（豊島区南長崎）への見学・利用のご相談、採用のお問い合わせ。フォームまたはお電話で受け付けています。",
        "/contact.html", ld) + nav("/contact.html") + f'''
<main>
<section class="hero-wrap"><div class="wrap hero single">
  <div class="kicker">CONTACT</div>
  <h1>見学・利用のご相談</h1>
  <p class="lead">見学のご希望、空き状況、送迎の範囲、受給者証の手続きなど、どんなことでもお気軽にご相談ください。求人・採用のお問い合わせもこちらから。</p>
</div></section>
<section class="tight"><div class="wrap">
  <div class="facts tel">{tels}</div>
</div></section>
</main>
{inquiry_form()}
''' + footer()


# =================================================================== 出力
PAGES = ["/", "/approach.html", "/lopp.html", "/compass.html", "/availability.html",
         "/recruit.html", "/contact.html", "/column/"]


# ── コラム（求職者向けの SEO 記事。オーナーの指示 2026-10-06：放デイ・福祉の求人で上位に出るよう、記事をどんどん書いて HP のコラムに反映する）──
# 記事は content/column/*.md。先頭に「key: value」の見出し（title / desc / date / tags / keywords）、"---" の行のあとが本文。
# 本文は見出し「## 」、箇条書き「- 」、番号「1. 」、強調「**」、リンク「[文](URL)」だけの簡単な書き方。
# 給与・手当・待遇の数字は書かない（募集要項は採用情報ページへ誘導する）。制度の説明は「目安」「自治体で確認」を添える。
COLUMN_DIR = HERE / "content" / "column"


def _inline(t):
    import re
    t = esc(t)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", r'<a href="\2">\1</a>', t)
    return t


def md_to_html(body):
    """見出し・段落・箇条書きだけの簡単な変換。"""
    out, para, ul, ol = [], [], [], []
    def flush():
        nonlocal para, ul, ol
        if para:
            out.append("<p>" + _inline(" ".join(para)) + "</p>"); para = []
        if ul:
            out.append("<ul>" + "".join(f"<li>{_inline(x)}</li>" for x in ul) + "</ul>"); ul = []
        if ol:
            out.append("<ol>" + "".join(f"<li>{_inline(x)}</li>" for x in ol) + "</ol>"); ol = []
    for line in body.split("\n"):
        st = line.strip()
        if not st:
            flush(); continue
        if st.startswith("## "):
            flush(); out.append(f"<h2>{_inline(st[3:])}</h2>"); continue
        if st.startswith("### "):
            flush(); out.append(f"<h3>{_inline(st[4:])}</h3>"); continue
        if st.startswith("- "):
            if para or ol: flush()
            ul.append(st[2:]); continue
        import re
        m = re.match(r"^\d+\. (.*)$", st)
        if m:
            if para or ul: flush()
            ol.append(m.group(1)); continue
        if ul or ol: flush()
        para.append(st)
    flush()
    return "\n".join(out)


def load_articles():
    arts = []
    for f in sorted(COLUMN_DIR.glob("*.md")):
        text = f.read_text(encoding="utf-8")
        headpart, _, body = text.partition("\n---\n")
        meta = {}
        for line in headpart.splitlines():
            if ":" in line:
                k, v = line.split(":", 1); meta[k.strip()] = v.strip()
        for k in ("title", "desc", "date"):
            assert meta.get(k), f"{f.name}: {k} がありません"
        a = dict(meta)
        a["slug"] = f.stem
        a["path"] = f"/column/{f.stem}.html"
        a["tags"] = [t.strip() for t in meta.get("tags", "").split(",") if t.strip()]
        a["body"] = body.strip()
        a["html"] = md_to_html(a["body"])
        a["updated"] = meta.get("updated", meta["date"])
        # 読む目安（日本語はおよそ 500 文字／分）
        a["minutes"] = max(1, round(len(a["body"]) / 500))
        arts.append(a)
    arts.sort(key=lambda a: (a["date"], a["slug"]), reverse=True)
    return arts


ARTICLES = load_articles()


def article_ld(a):
    return {"@context": "https://schema.org", "@type": "Article", "headline": a["title"],
            "description": a["desc"], "datePublished": a["date"], "dateModified": a["updated"],
            "mainEntityOfPage": BASE + a["path"], "inLanguage": "ja",
            "image": f"{BASE}/assets/photos/lopp-act-park.webp",
            "author": {"@type": "Organization", "name": "トリオキャリア株式会社", "url": CORP},
            "publisher": {"@type": "Organization", "name": SITE_NAME, "url": BASE,
                          "logo": {"@type": "ImageObject", "url": f"{BASE}/assets/photos/lopp-logo.webp"}}}


def article_card(a, i=0):
    tags = "".join(f'<span class="tag">{esc(t)}</span>' for t in a["tags"][:2])
    # 現れる動き（rv）は REVEAL_JS が付ける。HTML に rv を直接書くと、監視の対象外のまま透明で残ってしまう（2026-10-08 の不具合）
    return (f'<a class="col-card" href="{a["path"]}"><div class="col-tags">{tags}</div>'
            f'<h3>{esc(a["title"])}</h3><p>{esc(a["desc"])}</p>'
            f'<div class="col-meta"><time datetime="{a["date"]}">{a["date"].replace("-", ".")}</time>・約{a["minutes"]}分</div></a>')


def column_cta():
    return f'''<div class="col-cta">
  <div class="kicker">RECRUIT</div>
  <h2>一緒に遊び、一緒に育つ仲間を募集しています</h2>
  <p>ロップ（練馬区関町東・武蔵関駅徒歩約3分）とコンパスマイル落合南長崎（豊島区・落合南長崎駅徒歩約5分）で職員を募集中。募集要項は応募時点の最新の内容を採用情報ページでご確認ください。見学だけのお問い合わせも歓迎しています。</p>
  <div class="actions"><a class="btn accent wiggle" href="/recruit.html">採用情報を見る</a><a class="btn outline" href="/contact.html?kind=recruit#form">見学・応募の問い合わせ</a></div>
</div>'''


def page_column_index():
    ld = [crumbs([("ホーム", "/"), ("コラム", "/column/")]),
          {"@context": "https://schema.org", "@type": "CollectionPage", "name": "コラム（放課後等デイサービスで働く）",
           "url": BASE + "/column/", "hasPart": [{"@type": "Article", "headline": a["title"], "url": BASE + a["path"]} for a in ARTICLES]}]
    cards = "".join(article_card(a, i) for i, a in enumerate(ARTICLES))
    return head(
        f"コラム｜放課後等デイサービスで働く・児童指導員や保育士の求人を探す方へ｜{SITE_NAME}",
        "放課後等デイサービスの仕事内容、児童指導員・児童発達支援管理責任者の要件、保育士の転職、未経験からの始め方、練馬区・豊島区の求人の探し方を、練馬区関町東と豊島区南長崎で事業所を運営するトリオキャリアが解説します。",
        "/column/", ld, og_image="lopp-act-park.webp") + nav("/column/") + f'''
<main>
<section class="hero-wrap"><div class="wrap hero one">
  <div>
    <div class="kicker">COLUMN</div>
    <h1>{bouncy("放課後等デイサービスで")}<br>{bouncy("働く人のためのコラム")}</h1>
    <p class="lead">仕事の中身、資格の要件、保育士からの転職、未経験からの始め方、練馬区・豊島区での求人の探し方。放課後等デイサービス ロップ・コンパスマイル落合南長崎を運営するトリオキャリアが、求職者の方に向けて書いています。</p>
  </div>
</div></section>
<section class="tight"><div class="wrap">
  <div class="col-grid">{cards}</div>
  <p class="muted small">記事の内容は公開時点の一般的な情報です。資格・研修・制度の要件は自治体や年度で変わることがあるため、最新の案内でご確認ください。給与・休日などの募集要項は<a href="/recruit.html">採用情報</a>に掲載の最新の内容が優先します。</p>
  {column_cta()}
</div></section>
</main>
''' + footer()


def page_article(a):
    ld = [crumbs([("ホーム", "/"), ("コラム", "/column/"), (a["title"], a["path"])]), article_ld(a)]
    others = [b for b in ARTICLES if b["slug"] != a["slug"]]
    # 同じタグの記事を先に、足りなければ新しい順
    same = [b for b in others if set(b["tags"]) & set(a["tags"])]
    rel = (same + [b for b in others if b not in same])[:3]
    related = "".join(article_card(b, i) for i, b in enumerate(rel))
    tags = "".join(f'<span class="tag">{esc(t)}</span>' for t in a["tags"])
    return head(f"{a['title']}｜{SITE_NAME}", a["desc"], a["path"], ld, og_image="lopp-act-park.webp") + nav("/column/") + f'''
<main>
<article class="article">
  <div class="wrap narrow">
    <nav class="crumbs" aria-label="現在地"><a href="/">ホーム</a> › <a href="/column/">コラム</a></nav>
    <div class="col-tags">{tags}</div>
    <h1>{esc(a["title"])}</h1>
    <p class="col-meta">公開 <time datetime="{a["date"]}">{a["date"].replace("-", ".")}</time>{("・更新 " + a["updated"].replace("-", ".")) if a["updated"] != a["date"] else ""}・読む目安 約{a["minutes"]}分・<span>トリオキャリア株式会社（放課後等デイサービス ロップ・コンパスマイル落合南長崎）</span></p>
    <div class="col-body">{a["html"]}</div>
    <p class="muted small">この記事は公開時点の一般的な情報をもとに書いています。資格・研修・制度の要件は自治体や年度で変わることがあるため、最新の案内でご確認ください。募集要項（給与・休日・応募資格など）は<a href="/recruit.html">採用情報</a>に掲載の最新の内容が優先します。</p>
    {column_cta()}
  </div>
  <section class="tight"><div class="wrap">
    <div class="kicker">MORE</div>
    <h2>ほかの記事</h2>
    <div class="col-grid">{related}</div>
    <p><a class="btn outline" href="/column/">コラム一覧へ</a></p>
  </div></section>
</article>
</main>
''' + footer()


def write(path, html):
    out = OUT / "index.html" if path == "/" else (OUT / path.lstrip("/") / "index.html" if path.endswith("/") else OUT / path.lstrip("/"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html, encoding="utf-8")
    print(f"  wrote {out.relative_to(OUT.parent)}  {len(html.encode('utf-8')):,} bytes")


LOPP_ABOUT = [
    "ロップは、西武新宿線・武蔵関駅の南口から徒歩約3分、練馬区関町東の橋本ビル1階にある放課後等デイサービスです。上石神井駅からも徒歩圏（約1.3km）で、東伏見・上井草・西武柳沢の各駅からも通いやすい場所にあります。送迎は練馬区・武蔵野市・西東京市に対応しており、学校へのお迎えとご自宅への送りを行っています。",
    "「遊び」をメインに、お子さまの感覚特性にアプローチする「発達の土台づくり」を大切にしています。トランポリン・ハンモック・バランスボールなどを使った感覚統合の遊び、身体を大きく動かす運動遊び、少人数での集団療育を組み合わせ、机上のプリント課題やソーシャルスキルトレーニングは行いません。スタッフは感覚統合・ポリヴェーガル理論・原始反射などを学び、保育士・幼稚園教諭、児童指導員に加えて理学療法士・社会福祉士が在籍しています。",
    "施設内だけでなく、公園や室内遊園地、動物園などへ出かけるレクリエーションも実施しています。サービス提供時間は平日13:30〜17:00、土日祝と長期休み（平日を含む）は10:00〜16:00で、長期休暇中も朝から一日を通してお預かりできます。対象は小学生から高校生まで（発達障害・知的障害・身体障害のあるお子さま）で、定員は10名で、空き状況は曜日によって異なりますので、お気軽にお問い合わせください。",
]

COMPASS_ABOUT = [
    "コンパスマイル落合南長崎は、都営大江戸線・落合南長崎駅から徒歩約5分、西武池袋線・椎名町駅から徒歩約9分、豊島区南長崎の栄正印刷ビルにある放課後等デイサービスです。東長崎・中井・下落合の各駅からも近く、豊島区・新宿区・中野区の境目にあたる地域から通いやすい立地です。営業日は毎日送迎を行っており、学校へのお迎えとご自宅への送りに対応しています（範囲はお問い合わせください）。",
    "ロップと同じく「遊び」をメインに、感覚特性にアプローチする発達の土台づくりを大切にし、「思い切り遊びきる」時間を用意しています。トランポリンやボールプールのある遊戯スペースでの運動・感覚遊び、天井の高い活動室での集団活動、相談室での個別の関わりを組み合わせ、机上のプリント課題やソーシャルスキルトレーニングは行いません。スタッフは感覚統合・ポリヴェーガル理論・原始反射などの専門知識の習得に努め、保育士・幼稚園教諭、児童指導員、理学療法士が在籍しています。",
    "公園遊びを積極的に取り入れ、お花見・水遊び・芋ほり・いちご狩りなど季節の行事も行っています。サービス提供時間は平日13:30〜17:30、土日祝と長期休み（平日を含む）は10:00〜16:00で、定員は10名です。年末年始はお休みです（日程は年によって異なります）。対象は小学生から高校生まで（発達障害・知的障害・身体障害のあるお子さま）。利用料は世帯所得に応じた月額上限があり、おやつ代（1回50円）と外部レクリエーション代（0〜2,000円）は別途となります。",
]


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    write("/", page_index())
    write("/approach.html", page_approach())
    write("/lopp.html", page_facility(
        LOPP, "/lopp.html",
        # 入口の写真はページ上部に大きく出しているので、ギャラリーには入れない（同じ写真を並べない）。
        [("lopp-room.webp", "ロップの室内。トランポリン、バランスボール、ハンモック", "運動・感覚遊びのスペース")]
        + [ACT[k] for k in ("park", "kart", "star", "craft", "train")],
        "練馬区関町東、武蔵関駅から徒歩約3分。感覚統合療法や遊戯・運動療法の考え方をもとに、身体を思いきり使う遊びから発達の土台を育てます。練馬区・武蔵野市・西東京市への送迎に対応しています。",
        LOPP_ABOUT, "/lopp.html"))
    write("/compass.html", page_facility(
        COMPASS, "/compass.html",
        [("compass-exterior.webp", "コンパスマイル落合南長崎の入口。海の生き物のイラストが描かれたガラス面", "入口（栄正印刷ビル）"),
         ("compass-playroom.webp", "コンパスマイル落合南長崎の遊戯スペース。トランポリンとボールプール", "遊戯スペース"),
         ("compass-room-a.webp", "コンパスマイル落合南長崎の活動室", "活動室"),
         ("compass-room-b.webp", "コンパスマイル落合南長崎の活動室（天井の高い広い空間）", "活動室"),
         ("compass-consult.webp", "コンパスマイル落合南長崎の相談室", "相談室"),
         ("compass-map.webp", "コンパスマイル落合南長崎の壁に描かれた世界地図", "壁の世界地図")],
        "豊島区南長崎、落合南長崎駅から徒歩約5分、椎名町駅から徒歩約9分。遊びを中心とした支援と運動・感覚遊びを軸に、個別療育と集団療育を組み合わせてお子さまの成長を支えます。営業日は毎日送迎を行っています。",
        COMPASS_ABOUT, "/compass.html"))
    write("/availability.html", page_availability())
    write("/recruit.html", page_recruit())
    write("/contact.html", page_contact())
    write("/column/", page_column_index())
    for a in ARTICLES:
        write(a["path"], page_article(a))
    # 前に作った記事の HTML が content から消えていたら出力からも消す（古い記事を配信し続けない）
    keep = {a["slug"] + ".html" for a in ARTICLES} | {"index.html"}
    for old in (OUT / "column").glob("*.html"):
        if old.name not in keep:
            old.unlink(); print(f"  removed {old.relative_to(OUT.parent)}")

    (OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n", encoding="utf-8")
    urls = "".join(f"<url><loc>{BASE}{p}</loc></url>" for p in PAGES)
    urls += "".join(f"<url><loc>{BASE}{a['path']}</loc><lastmod>{a['updated']}</lastmod></url>" for a in ARTICLES)
    (OUT / "sitemap.xml").write_text(
        f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n',
        encoding="utf-8")
    (OUT / "_headers").write_text(
        "/*\n  X-Content-Type-Options: nosniff\n  Referrer-Policy: strict-origin-when-cross-origin\n"
        "/assets/photos/*\n  Cache-Control: public, max-age=31536000, immutable\n"
        "/assets/docs/*\n  Cache-Control: public, max-age=3600\n", encoding="utf-8")
    print("done.")


if __name__ == "__main__":
    main()
