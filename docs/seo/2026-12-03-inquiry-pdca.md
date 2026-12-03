# 2026-12-03 トリオキャリア｜日報再開・Cowork待機6件の実行台帳

対象は会社HP・保育HP・放課後デイの3サイト。指示書：`docs/handoff/ack/2026-12-03-cowork-to-codex-backlog.md`。以下の変更前の記録を、6件の実装より先に保存する。

## 0. 日報・KPI更新の再開

既存日報タスクは12/01の最終実行が failed、設定は paused だった。停止した詳細理由は**不明**。12/03に同じ既存タスクを有効化し、毎朝08:30 JSTを維持（次回12/04）。新規タスク・重複通知は作成していない。次回の実行成功はまだ確認できていない。

Windsor.aiの接続・フィールド・読取オプションを確認してGA4/GSC取得を試行したが、Free上限1アカウントに対して8接続のため読み取り停止との応答。契約・接続を変更していない。この制限が12/02・12/03欠報の原因だったかは不明。欠けた日の数字を作って埋めない。

| 指標・期間 | 会社HP | 保育HP | 放課後デイ |
|---|---|---|---|
| GA4 12/02 JST：アクティブ・新規・セッション・PV | 未取得 | 未取得 | 未取得 |
| 前日比PV | 未算出 | 未算出 | 未算出 |
| GA4 11/26〜12/02 JST：期間ユーザー・セッション・PV | 未取得 | 未取得 | 未取得 |
| GA4 12/01〜02 JST：当月累計 | 未取得 | 未取得 | 未取得 |
| GSC最新確定日／表示・クリック・CTR・平均順位 | 未取得 | 未取得 | 未取得 |
| 流入元・入口／主要ページ・CTA・フォーム開始／成功イベント | 未取得 | 未取得 | 未取得 |
| 匿名照合済み外部実受付・種類別件数 | 未照合 | 未照合 | 未照合 |
| 真正な外部有効CVR | 未算出 | 未算出 | 未算出 |

GA4 property 562097032、hostname別、Asia/Tokyo。GSCは各サイトの既存プロパティ、America/Los_Angeles、`include_fresh_data=false`。でじるみは会社HPの内数であり別合算しない（新しい数値は未取得）。検索語本文・個人情報は取得していない。イベント数を実受付数に代用しない。Make稼働・キュー・担当受信は今回未取得であり正常とは判定していない。

`dashboard/latest.json`の実測系列は最終取得済みGA4 11/30 JST・GSC 11/28 PTを過去履歴として保持。現在の最新確定日とは呼ばない。12/03の取得停止状態を追加し、画面では最新指標を「未取得」、グラフを過去実測として明示する。欠測日の0補完は行わない。

### 12/02判定分の持越し評価

| 施策 | D0 | 今回必要な同一定義の値 | 今回の結果 | 過去の変更前・既知値 |
|---|---|---|---|---|
| 保育トップ説明文 D+14 | 11/18 | GSCページ別 11/18〜12/01 PT 表示・クリック・平均順位 | 未取得／効果未判定 | 11/09〜15 PT：65表示・1クリック・5.66位 |
| 保育コラム6本の採用前見学リンク D+14 | 11/18 | GA4同じ6本のPV合計 11/25〜12/01 JST | 未取得／効果未判定 | 11/11〜17：14PV、11/18〜24：5PV |
| 保育コラム一覧ボタン D+7 | 11/25 | GA4一覧PV・cta_click 11/25〜12/01 JST | 未取得／効果未判定 | 11/18〜24：取得行なし（0確定ではない） |

対象6本は午睡・配置基準・自園調理・乳児の一日・乳児の運動発達・連絡帳。新規2記事を混ぜない。値が取得できた既存日報で同じ期間を再評価する。取得前に評価中のページを再変更しない。

再取得できた回は、GA4/GSCの最新確定日と要求期間の実測を確認してから `dataAvailability.status` のblocked状態を解除・更新する。過去系列の日付の付け替えや日別ユーザーの足し算は行わない。

## 1〜6. 実装前のベースライン（12/03、コード変更前に記録）

共通GA4期間は11/26〜12/02 JST。GSCは最新確定日を確認できないため、同日終端の確定7日・28日そのものが未取得。11/28を現在の最新確定日と仮定しない。下表の未取得はすべてWindsor利用上限による。効果は全件未判定。

| 順番 | 対象ページ | 変更前に必要な数字 | 変更前の記録 | 実装前状態 |
|---|---|---|---|---|
| 1 | 保育 /recruit/weekend-open-nursery-job-guide | 7日PV・cta_click | 未取得／未取得 | 待機 |
| 2 | 保育 /faq | 7日PV・当該ページcta_click | 未取得／未取得 | 待機 |
| 3 | 放デイ /approach | GSC確定7日・28日 表示／クリック／平均順位、7日PV | 全項目未取得 | 待機 |
| 4 | 放デイ /availability | GSC確定7日・28日 表示／クリック／平均順位、7日PV | 全項目未取得 | 待機 |
| 5 | 保育 /recruit/nurse-nursery-application-motivation-guide | GSC確定7日 表示／クリック／平均順位 | 未取得。過去参考11/16〜22 PTは71表示・1クリック・13.69位 | 公式応募資格をGETで確認後に実装 |
| 6 | 保育 /recruit/setagaya-hoikushi-job-guide | 7日PV・cta_click、リンク先3本の各7日PV | 全項目未取得 | 待機 |

6のリンク先は /recruit/komazawa-hoikushi.html、/recruit/umegaoka-hoikushi.html、/recruit/hoiku-assistant-guide.html。日報・ベースライン保存後、指示された8か所の文字列のみ順に置換する。

## 公開・D0・判定日（12/03確定）

実装前ベースラインは先行コミット [c7feb575](https://github.com/t-ooku/trioland-social-publisher/commit/c7feb57522a117419fd2252ead6c85a91e6cfa82) に保存後、順番1→6で指定の8か所を置換した。6件の実装コミットはすべて [ad357b6a](https://github.com/t-ooku/trioland-social-publisher/commit/ad357b6aa4b053a893c2199745392536f94c2406)。生成元2ファイルと対象HTML6枚を同期し、他の公開本文には変更を加えていない。

| 順番・実施内容 | 公開GET（JST）・確認結果 | D0 | 変更前の数字 | 判定日 |
|---|---|---|---|---|
| 1 [土日祝ガイド](https://hoiku.triocareer.jp/recruit/weekend-open-nursery-job-guide)：営業時間1文 | 12/03 16:08、200、土・日・祝が8:00〜17:00を確認 | 2026-12-03 | 7日PV・CTA：未取得 | D+7 12/10、D+14 12/17 |
| 2 [FAQ](https://hoiku.triocareer.jp/faq)：相談リンク3つに#form | 12/03 16:08、200、href="/contact.html#form"が正確に3つ | 2026-12-03 | 7日PV・当該ページCTA：未取得 | D+7 12/10、D+14 12/17 |
| 3 [支援について](https://afterschool.triocareer.jp/approach)：title引数 | 12/03 16:09、200、titleに「遊び中心の発達支援」。公開bodyは変更前と一致 | 2026-12-03 | GSC確定7/28日 表示・クリック・順位、7日PV：全項目未取得 | D+7 12/10、D+14 12/17、D+28 12/31 |
| 4 [空き状況](https://afterschool.triocareer.jp/availability)：title引数 | 12/03 16:09、200、titleに「練馬区・豊島区の空き状況」。公開bodyは変更前と一致 | 2026-12-03 | GSC確定7/28日 表示・クリック・順位、7日PV：全項目未取得 | D+7 12/10、D+14 12/17、D+28 12/31 |
| 5 [看護師ガイド](https://hoiku.triocareer.jp/recruit/nurse-nursery-application-motivation-guide)：descriptionのみ | 12/03 16:08、200、descriptionに「なぜ保育園か」。title不変 | 2026-12-03 | GSC確定7日：未取得。過去参考71表示・1クリック・13.69位は11/16〜22 PT | D+7 12/10、D+14 12/17、D+28 12/31 |
| 6 [世田谷ガイド](https://hoiku.triocareer.jp/recruit/setagaya-hoikushi-job-guide)：関連3リンク | 12/03 16:08、200、指定3hrefあり。リンク先3本もGET→200（.htmlから正規URLへ転送） | 2026-12-03 | ガイド7日PV/CTA、3リンク先各7日PV：全項目未取得 | D+7 12/10、D+14 12/17 |

5の前提は実装前12/03 16:06 JSTに[公式採用ページ](https://www.triocareer.jp/company/recruit/)をGET（200）し、保育士の対象に「保育士・看護師・准看護師」があることを確認。根拠未確認のまま実装したものではない。1の時間は生成元KOMA/UMEの既存値に一致。ガイド3枚の独立生成元は本リポジトリに見当たらず、既存保守処理 `tools/recruit_quality.py` は今回の3枚を再変更しないことも確認（updated 0 files）。

3・4・5のtitle/descriptionは12/31（D+28）まで追加変更を重ねない。1・2・6は12/10・17に同じページ・定義で比較し、6はガイド自身のCTA減少も確認する。全件、数値取得制限中につき**効果未判定**。未取得を0として差分・率を計算しない。

### 検証証拠

- [Build site #47055425601](https://github.com/t-ooku/trioland-social-publisher/actions/runs/47055425601)、[Build afterschool site #47055425503](https://github.com/t-ooku/trioland-social-publisher/actions/runs/47055425503)、[採用ガイド保守 #47055425481](https://github.com/t-ooku/trioland-social-publisher/actions/runs/47055425481) はすべて成功。
- [site-smoke #47055537131](https://github.com/t-ooku/trioland-social-publisher/actions/runs/47055537131) 成功。先行[site-smoke #47055466896](https://github.com/t-ooku/trioland-social-publisher/actions/runs/47055466896)もGET検査・画像検査成功。Cloudflareの保育Pages・放デイPages・Workerビルドの成功checkと上表の実配信本文を別々に確認。
- ローカル：Python生成元2本の構文、URL正規化の単体テスト8件、`test/dashboard-data-state.test.mjs` の取得停止／旧形式双方の表示テストが成功。ローカルの部分取得環境ではサイトマップ参照先14枚が無いため全サイト照合は未完了とし、フルリポジトリの上記CIで正規化・公開sitemap検査成功を確認。
- 再生成後の評価中HTML28枚はmainの元blobと一致。CI後のmainツリーでも同じ28枚のblob不変。変更ファイル一覧に会社HP／WordPress／テーマはない。リンク先3本も変更していない。
- KPIデータ更新の[KPI検査 #47055134381](https://github.com/t-ooku/trioland-social-publisher/actions/runs/47055134381)成功。管理画面の最新カード／表／イベントは取得停止時に「未取得」、過去の実測グラフは保持する。Workerビルド成功は確認したが、今回本人セッションでのKPI実画面操作は実施していない。
- MakeはCIログで `UNKNOWN (Read-only Make API token not configured)`、担当受信もUNKNOWN。検査job成功をメール中継正常とは扱わない。Free契約変更やAPIトークン追加は求めていない。

## 入れたもの・入れなかったもの

**入れたもの：指定6件すべて、日報・dashboard/latest.jsonの12/03更新、既存日報の再開、取得停止を明示するKPI表示。**

**入れなかったもの：新しいGA4/GSC実数（Windsor利用上限で取得不可）、欠報日の架空補完、未照合の問い合わせ件数、効果の断定。指定6件の実装見送りは0件。**

本番フォーム送信、Make再送・削除、評価中ページの編集、WordPressテーマの再生成・上書き、新規定期タスクは行っていない。

## 変更しない対象

評価中の保育トップ・梅ヶ丘園・コラム一覧と記事、放デイトップ・ロップ・採用・コラム、会社でじるみ説明文・コールセンタータイトルは変更しない。WordPress本番・テーマ・会社保育事業ページ生成元、フォーム項目／宛先も変更しない。本番送信・Make再送／削除・D1書込・課金変更は行わない。

次の既存判定：12/06会社コールセンターD+14、12/07保育梅ヶ丘／放デイトップ／放デイコラムD+7・保育canonical D+28、12/08放デイ採用D+14・ロップD+7、12/09保育コラム一覧D+14。新しい評価は既存日報で追跡する。
