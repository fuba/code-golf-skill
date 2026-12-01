# Perl 版の検証

[コードゴルフスキル](../.agents/skills/code-golf/SKILL.md)は、テストを先に作り、通過した初稿を利用者に渡しながら、候補を短縮していく手順を定める。チェッカーは Python 3 の標準ライブラリを使い、提出用の Perl ソースをファイルとして実行する。

## 検証結果

ローカルの Perl 5.40.1 と Python 3.14.4 でチェッカーのテスト 7 件が通過した。UTF-8 と CRLF のバイト比較、ファイル実行での UTF-8 入出力、末尾改行、入力が `0` の場合、shebang、異常終了、タイムアウト、空のテスト定義を確認した。

公開過去問「Counter Counter」では、公式例 2 件と境界例 2 件を先に用意し、74 バイトの初稿を確認した。続けて正規表現のマッチ数から変換演算子の戻り値を使う形に変更し、47 バイト、45 バイトに短縮した。全 3 版が、手計算例と、別実装から生成した全列挙・シード固定の乱数・長い行を合わせた 31 ケースを通過した。 [問題ページ](https://perlbatross.kayac.com/contest/2025fukuoka/challenge/1)

検証範囲はローカル実行と公開情報の確認。2026 年予選の FAQ に掲載されている Perl は、WASI 上の 5.44.0。 [2026年予選の公式 FAQ](https://perlbatross.kayac.com/contest/2026tokyo/challenge/1)

```sh
python3 -B -m unittest discover -s .agents/skills/code-golf/tests -v
```
