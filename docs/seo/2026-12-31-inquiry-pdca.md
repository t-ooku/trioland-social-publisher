# トリオキャリア｜問い合わせ改善日報（2026-12-31 08:30 JST枠）

- **KPI欠測。** 12/30、直近7日（12/24〜30）、当月累計（12/1〜30。31日はまだ未完了）のPV・セッション・GSC CTR・有効問い合わせ/CVRは会社HP（内数でじるみ）、保育、放課後デイとも未取得または未照合。GA4 562097032の12/30匿名セッションを今日再試行したがWindsor Free 1枠に8接続（GA4 2・GSC 6）で取得停止。許可済みの別集計の新着なし。フォーム成功と実受付は別。dashboard/latest.jsonは12/03更新（GA4 11/30 JST、GSC 11/28 PT）のまま。欠測を0にしない。
- **技術点検。** 08:30枠の公開GitHub一覧で最新 [site-smoke #225](https://github.com/t-ooku/trioland-social-publisher/actions/runs/52671300794)（12/30 03:29、成功）を取得。ジョブ成功、Make中継の読取ステップも終了したが、注記は読取トークン未設定でUNKNOWN。メール実到達は未照合。追加実行・本番フォーム送信なし。
- **D+28（D0＝12/03の3施策）判定。** [D0台帳](2026-12-03-inquiry-pdca.md)との照合と08:30枠の直接GETで下記3ページすべてHTTP200、配信文言維持。GSC確定表示・クリック・平均順位、GA4 PV/CTA、有効受付の同条件比較は未取得のため効果未判定。経過28日を成功/失敗の証拠にしない。現行維持、追加変更なし。
  - [放デイ /approach](https://afterschool.triocareer.jp/approach)：title「遊び中心の発達支援」維持。
  - [放デイ /availability](https://afterschool.triocareer.jp/availability)：title「練馬区・豊島区の空き状況」維持。
  - [保育 看護師志望動機ガイド](https://hoiku.triocareer.jp/recruit/nurse-nursery-application-motivation-guide)：description「なぜ保育園か」維持。D0以前参考の71表示・1クリック・平均13.69位（11/16〜22 PT）は比較対象の確定値にしない。資格欄の不整合は別件。
- **Cowork受領・公開。** [12/30 ACK](../handoff/ack/2026-12-30-cowork-ack.md)で日報受領と勤務時間応相談ガイド（囲み1・段落3・リンク2の差替え案、同日時点の確認文）の提案を確認。担当の手元390/1280px確認は実装や公開ではない。12/31同名ACKは取得時点未収録。公開[ガイド](https://hoiku.triocareer.jp/recruit/hoikushi-job-negotiable-hours-guide) HTTP200、旧9/17表記あり、提案未公開。Cowork記録順番待ちは24件。B-1（園ページ）→B-3（共通フォーム内案内）は引き続きCodex担当。main両HTMLと直接GETの[駒沢大学園](https://hoiku.triocareer.jp/komazawa)、[相談フォーム](https://hoiku.triocareer.jp/contact?destination=komazawa)、[会社のお知らせ](https://www.triocareer.jp/information/)（HTTP200）には2027年4月案内なし。B-2/B-4は別の会社WordPress作業、12/30 ACKでは未公開。
- **次の優先順。** B-1→B-3の公開証拠を既存担当で追う。12/17了承済みは0・1歳児のみ、空き数・入園保証なし。本日まで12月時点の文、1月に公開する場合は受付状況を所有者に再確認し、全箇所の時点表記を揃える。常勤採用フォーム資格欄は所有者の条件確認待ち。日報以外の実装・再依頼・公開・設定変更・接続解除・課金・送信なし。
