"""放デイサイトの問い合わせを増やすための追加（2026-12-07、所有者の指示）。pretty_urls.py の最初に CI で毎回呼ぶ。

1. 見学・相談フォームに「見学の希望日（第1・第2希望）」「ご希望の時間帯」（任意）を足す。
   担当者に届くメール本文（message）の先頭に「見学の希望：…」として入れる（Worker・Make は変えない）。
2. 「受給者証がまだの方へ」の案内ページ /jukyusha を作り、問い合わせページと施設ページの「利用までの流れ」からリンクする。
   手続きの内容は練馬区・豊島区の公式ページ・手引き（下の SOURCES）に書いてあることだけを書く。

Cowork は 84KB の afterschool/build_site.py を GitHub に丸ごと送れないため、生成された HTML に当てる。
build_site.py に同じものが入ったら（f-visit1 がある）何もしない。目印が見つからないときは止まる（壊れたページを公開しない）。
"""
import pathlib
import re

SITE = pathlib.Path(__file__).resolve().parent.parent / "site"
BASE = "https://afterschool.triocareer.jp"

VISIT_ANCHOR = '      <p class="hint">送迎の可否を確認するために伺います。番地までは不要です。</p>\n    </div>\n'
VISIT_FIELDS = VISIT_ANCHOR + '''    <div class="row use-only">
      <div class="field"><label for="f-visit1">見学の希望日（第1希望・任意）</label>
        <input id="f-visit1" name="visit1" type="date"></div>
      <div class="field"><label for="f-visit2">見学の希望日（第2希望・任意）</label>
        <input id="f-visit2" name="visit2" type="date"></div>
    </div>
    <div class="use-only">
      <div class="field"><label for="f-visittime">ご希望の時間帯（任意）</label>
        <select id="f-visittime" name="visittime"><option value="">選択してください</option><option value="平日の午後">平日の午後</option><option value="土日祝・長期休み">土日祝・長期休み</option><option value="いつでもよい・相談したい">いつでもよい・相談したい</option></select></div>
      <p class="hint">見学の日時は、事業所から折り返しご連絡して決めます。受給者証がまだの方も、見学・ご相談できます。</p>
    </div>
'''
JS_ANCHOR = '    delete data.kind; delete data.agree;\n'
JS_NEW = '''    var visit = [];
    if (!recruit) {
      if (data.visit1) visit.push("第1希望 " + data.visit1);
      if (data.visit2) visit.push("第2希望 " + data.visit2);
      if (data.visittime) visit.push("時間帯 " + data.visittime);
      if (visit.length) data.message = "見学の希望：" + visit.join("／") + (data.message ? " ／ " + data.message : "");
    }
    delete data.visit1; delete data.visit2; delete data.visittime;
''' + JS_ANCHOR
INIT_ANCHOR = '  kind.addEventListener("change", syncKind);\n'
INIT_NEW = '''  var today = new Date(Date.now() + 9 * 3600 * 1000).toISOString().slice(0, 10);
  form.querySelectorAll('input[type="date"]').forEach(function (el) { el.min = today; });
''' + INIT_ANCHOR

STEP_ANCHOR = '<p>お住まいの区市町村で通所受給者証を申請します。申請中の方もご相談ください。</p>'
STEP_NEW = '<p>お住まいの区市町村で通所受給者証を申請します。申請中の方もご相談ください。<a href="/jukyusha.html">受給者証の取り方を見る</a></p>'

CONTACT_ANCHOR = '</div></section>\n</main>\n'
CONTACT_BOX = '''</div></section>
<section class="tight"><div class="wrap">
  <div class="note-box" style="background:#fff7ea;border:2px solid #f3c98b;border-radius:16px;padding:16px 18px">
    <b style="font-size:17px">受給者証がまだの方も、先に見学・ご相談できます</b>
    <p style="margin:8px 0 0">放課後等デイサービスを使うには、お住まいの区市町村が出す「通所受給者証」が必要です。申請の前でも、申請中でも大丈夫です。見学のときに、手続きの進め方もご説明します。</p>
    <p style="margin:8px 0 0"><a href="/jukyusha.html">受給者証の取り方（練馬区・豊島区）を見る</a></p>
  </div>
</div></section>
</main>
'''

SOURCES = [
    ("練馬区「障害児通所支援とは」", "https://www.city.nerima.tokyo.jp/hokenfukushi/shogai/shogaiji/syougaijituusyosien.html"),
    ("練馬区「障害児通所支援サービスの利用と支払い」", "https://www.city.nerima.tokyo.jp/hokenfukushi/shogai/shogaiji/tuusyoriyousiharai.html"),
    ("豊島区「障害児通所支援の手引き」（令和7年9月版・PDF）", "https://www.city.toshima.lg.jp/documents/32298/syougaijituusyosiennnotebiki.pdf"),
]
TITLE = "受給者証がまだの方へ｜放課後等デイサービスを使うまでの流れ（練馬区・豊島区）｜トリオキャリア 放課後等デイサービス"
DESC = "放課後等デイサービスを使うときに必要な通所受給者証の取り方を、練馬区・豊島区の窓口と手引きをもとにまとめました。受給者証がまだの方も、ロップ・コンパスマイル落合南長崎の見学・ご相談ができます。"

GUIDE_MAIN = '''<main>
<section class="hero-wrap"><div class="wrap hero single">
  <div class="kicker">GUIDE</div>
  <h1>受給者証がまだの方へ</h1>
  <p class="lead">放課後等デイサービスを使うときに必要な「通所受給者証」の取り方をまとめました。受給者証がまだの方も、申請中の方も、先に見学・ご相談いただけます。</p>
  <div class="actions"><a class="btn accent" href="/contact.html#form">見学・利用を相談する</a></div>
</div></section>

<section class="tight"><div class="wrap">
  <h2>受給者証とは</h2>
  <p>放課後等デイサービスを使うときに、お住まいの区市町村が出す証明書です。利用できる日数（支給量）や、毎月の利用料の上限額が書かれています。利用料は原則１割の負担で、世帯の所得に応じて月の上限額が決まります（豊島区の手引きでは、月0円／4,600円／37,200円の区分です）。</p>
</div></section>

<section class="tight"><div class="wrap">
  <h2>受給者証を受け取るまでの流れ</h2>
  <p>豊島区の手引きに書かれている順番です。練馬区も、申請のあとに区の職員による聞き取りがあり、受給者証が届いてから事業所と契約します。くわしい手順は、お住まいの区市町村の窓口でご確認ください。</p>
  <div class="steps">
    <div><b>1. 区役所に相談</b><p>まず、お住まいの区市町村の障害福祉の窓口に相談します。必要な書類を案内してもらえます。</p></div>
    <div><b>2. 事業所の見学・相談</b><p>使いたい事業所を見学します。この時点では受給者証がなくても大丈夫です。</p></div>
    <div><b>3. 書類の準備・申請</b><p>申請書のほか、医師の意見書（診断書）や通級の証明書などが必要です。豊島区では、障害者手帳をお持ちの方はこれらが不要です。障害児支援利用計画（案）は、相談支援事業所に頼むか、保護者が作る（セルフプラン）こともできます。</p></div>
    <div><b>4. 区の職員との面談</b><p>お子さまのご様子やご家族の状況を伺う聞き取りがあります（豊島区は予約制・約30分）。</p></div>
    <div><b>5. 受給者証が届く</b><p>支給が決まると受給者証が交付されます。豊島区では、2週間程度で自宅に郵送されます。</p></div>
    <div><b>6. 事業所と契約・利用開始</b><p>受給者証が届いたら、事業所と契約して利用を始めます。</p></div>
  </div>
</div></section>

<section class="tight"><div class="wrap">
  <h2>相談の窓口</h2>
  <div class="facts">
    <div><b>練馬区</b>お住まいの地域を担当する総合福祉事務所の障害者支援係</div>
    <div><b>豊島区</b>障害福祉課 児童・障害児支援グループ（豊島区役所4階）<br><a href="tel:0345662451">03-4566-2451</a></div>
  </div>
  <p class="note">ロップは練馬区・武蔵野市・西東京市、コンパスマイル落合南長崎は豊島区・新宿区の一部への送迎のご相談を受けています。そのほかの市区町村にお住まいの方は、お住まいの市区町村の障害福祉の窓口にご相談ください。</p>
</div></section>

<section class="tight"><div class="wrap">
  <h2>まずは見学から、お気軽に</h2>
  <p>「受給者証の申請はまだ」「どこに相談すればいいか分からない」という段階でも大丈夫です。見学のときに、手続きの進め方や空き状況、送迎の範囲もお伝えします。</p>
  <div class="actions"><a class="btn accent" href="/contact.html#form">見学・利用を相談する</a><a class="btn outline" href="/lopp.html">ロップ（練馬区）</a><a class="btn outline" href="/compass.html">コンパスマイル（豊島区）</a></div>
  <p class="note">出典：''' + "／".join(f'<a href="{u}" target="_blank" rel="noopener">{t}</a>' for t, u in SOURCES) + '''。手続きは変わることがあります。最新の内容は各区の窓口でご確認ください。（2026年12月時点）</p>
</div></section>
</main>
'''


def must_replace(text, old, new, name):
    if text.count(old) != 1:
        raise SystemExit(f"cv_patch: anchor not found once in {name}: {old[:50]!r}")
    return text.replace(old, new)


def make_guide(contact):
    head, _, rest = contact.partition("<main>")
    _, _, tail = rest.partition("</main>\n")
    footer = tail[tail.index("<footer"):]
    head = re.sub(r'<script type="application/ld\+json">.*?</script>\n?', "", head, flags=re.S)
    head = re.sub(r"<title>.*?</title>", f"<title>{TITLE}</title>", head)
    head = re.sub(r'(<meta (?:name="description"|property="og:description") content=")[^"]*"', lambda m: m.group(1) + DESC + '"', head)
    head = re.sub(r'(<meta property="og:title" content=")[^"]*"', lambda m: m.group(1) + TITLE + '"', head)
    head = head.replace(f'{BASE}/contact"', f'{BASE}/jukyusha"').replace(f'{BASE}/contact.html"', f'{BASE}/jukyusha"')
    ld = ('<script type="application/ld+json">{"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":['
          f'{{"@type":"ListItem","position":1,"name":"ホーム","item":"{BASE}/"}},'
          f'{{"@type":"ListItem","position":2,"name":"受給者証がまだの方へ","item":"{BASE}/jukyusha"}}]}}</script>\n')
    head = head.replace("</head>", ld + "</head>")
    if "/jukyusha" not in head:
        raise SystemExit("cv_patch: canonical not replaced")
    return head + GUIDE_MAIN + footer


def main():
    contact_p = SITE / "contact.html"
    contact = contact_p.read_text(encoding="utf-8")
    if 'id="f-visit1"' in contact:
        print("cv_patch: already in build_site.py, nothing to do")
        return
    for name in ("contact.html", "recruit.html"):
        p = SITE / name
        t = p.read_text(encoding="utf-8")
        t = must_replace(t, VISIT_ANCHOR, VISIT_FIELDS, name)
        t = must_replace(t, JS_ANCHOR, JS_NEW, name)
        t = must_replace(t, INIT_ANCHOR, INIT_NEW, name)
        if name == "contact.html":
            t = must_replace(t, CONTACT_ANCHOR, CONTACT_BOX, name)
        p.write_text(t, encoding="utf-8")
    for name in ("lopp.html", "compass.html"):
        p = SITE / name
        p.write_text(must_replace(p.read_text(encoding="utf-8"), STEP_ANCHOR, STEP_NEW, name), encoding="utf-8")
    (SITE / "jukyusha.html").write_text(make_guide(contact), encoding="utf-8")
    sm = SITE / "sitemap.xml"
    s = sm.read_text(encoding="utf-8")
    if "/jukyusha" not in s:
        s = must_replace(s, f"<url><loc>{BASE}/contact.html</loc></url>",
                         f"<url><loc>{BASE}/contact.html</loc></url><url><loc>{BASE}/jukyusha.html</loc><lastmod>2026-12-07</lastmod></url>", "sitemap.xml")
        sm.write_text(s, encoding="utf-8")
    print("cv_patch: visit-date fields, jukyusha guide and links added")


if __name__ == "__main__":
    main()
