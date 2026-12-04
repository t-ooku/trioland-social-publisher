"""保育HP（site/）の採用ページを「求人4枠」にする。recruit_license_field.py の最後に CI で毎回呼ぶ。

2026-12-04 馬場さんの依頼：「放デイの採用ページのように、保育士正社員・保育士パート・保育補助契約社員・
保育補助パートの4つにしたい。問い合わせ項目も放デイと同様に希望する雇用形態を追加したい」。
所有者の指示で、条件は求人サイト（ジョブメドレーの両園の掲載、最終更新 2026-11-25〜11-30）から転記した。
- 採用ページ：求人カード4枚（雇用形態・給与・勤務時間・休日・仕事内容・応募資格・待遇）、30秒まとめと表の給与、
  見出し・説明文。
- 採用フォーム（採用ページ）：「希望する雇用形態」（必須：正社員／契約社員／パート／まだ決めていない・相談したい）。
  担当者に届くメール本文（message）の先頭に「希望する雇用形態：…」を入れる（希望職種・資格と同じ扱い）。
  カードの「この求人に応募・相談する」で、希望職種と雇用形態を選んだ状態にする。
- 見学フォーム（contact.html）は共通のスクリプトだけ同じものにする（動きは変わらない）。

Cowork は 100KB の build_site.py を GitHub に丸ごと送れないため、build_site.py を直した結果の
「生成HTMLの差分」を tools/recruit_jobs4.txt に置き、ここで当てる。build_site.py に同じ内容が入ったら
（id="f-employment" がある）何もしない。目印が見つからないときは止まる（壊れたページを公開しない）。
"""
import pathlib
import sys



def load(path):
    """=== ファイル名 / --- OLD / --- NEW / === END のブロックを読む（区切り行の前後の改行は区切りの一部）。"""
    text = path.read_text(encoding="utf-8")
    data = {}
    for block in text.split("\n=== END")[:-1]:
        head, rest = block.split("\n--- OLD\n", 1)
        name = head.rsplit("=== ", 1)[1].strip()
        old, new = rest.split("\n--- NEW\n", 1)
        data.setdefault(name, []).append((old, new))
    return data


DATA = load(pathlib.Path(__file__).with_name("recruit_jobs4.txt"))
# 2026-12-04 追加：保育士の入社祝い金（recruit_jobs4_bonus.txt。求人4枠のあとに当てる）
for _name, _pairs in load(pathlib.Path(__file__).with_name("recruit_jobs4_bonus.txt")).items():
    DATA.setdefault(_name, []).extend(_pairs)
DONE = 'id="f-employment"'


def patch_file(path, pairs):
    html = path.read_text(encoding="utf-8")
    if "data-pick-job" in html:
        return False
    for old, new in pairs:
        if html.count(old) != 1:
            raise SystemExit(f"recruit_jobs4: anchor not found once in {path.name}: {old[:60]!r}")
        html = html.replace(old, new)
    path.write_text(html, encoding="utf-8")
    return True


def main(root):
    site = pathlib.Path(root)
    changed = [name for name, pairs in DATA.items() if patch_file(site / name, pairs)]
    rc = (site / "recruit.html").read_text(encoding="utf-8")
    if DONE not in rc or rc.count('data-pick-emp=') != 8:
        raise SystemExit("recruit_jobs4: recruit page without the employment field or the 4 job cards")
    print(f"recruit jobs4: {len(changed)} pages updated ({', '.join(changed) or 'none'})")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "site")
