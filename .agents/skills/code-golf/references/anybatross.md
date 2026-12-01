# Anybatross の運用

対象 Hole の問題ページと FAQ を正本にする。予選・決勝や開催年によって、締切、AI 利用条件、公開範囲やランタイムが変わり得る。問題ページにサンプル解がある場合は、公式例からローカルの期待出力を作る際に使える。 [2026年の公式開催案内](https://blog.yapcjapan.org/entry/2026/11/16/211758)

## 採点と提出

- AC のスコアはソースのバイト数から Hole の Par を引いた値。提出した中で最短の AC が順位に使われる。空白・ソース中の改行・shebang もバイト数に入る。貼り付け後は必要に応じてエディタの改行とバイト数を確かめる。 [公式 FAQ](https://perlbatross.kayac.com/contest/2026tokyo/challenge/1) · [KAYAC の開催告知](https://techblog.kayac.com/anybatross-yapc2025fukuoka)
- 2026 年予選の画面は毎分 4 回までと案内している。初稿に提出枠を使い、枠が埋まっている間は最新の最短版で次の提出を準備する。TLE が起動遅延と考えられるときは、公式案内に沿って枠内で再試行する。 [公式 FAQ](https://perlbatross.kayac.com/contest/2026tokyo/challenge/1)
- テストの照合対象は標準出力。2026 年予選の公開 FAQ では標準エラー出力は無視され、1 ケースの実行上限は 3 秒。ローカルテストでは仕様に書かれた改行と空白も含めて比較する。ローカル通過の記録とサイトの AC はそれぞれの結果を記載する。 [公式 FAQ](https://perlbatross.kayac.com/contest/2026tokyo/challenge/1)

## ランタイム

2026 年予選の公開 FAQ では WASM/WASI Preview 1 上に Perl 5.44.0（zeroperl ベース）、Ruby 4.0.7、Python 3.15.0、QuickJS NG v0.17.0（`--std --script`）、PHP 8.2.6 CLI が掲載されている。実行時は対象 Hole の FAQ で再確認する。JavaScript を選ぶ場合は `std.in` と `std.out` を使う QuickJS の入出力に合わせる。 [公式 FAQ](https://perlbatross.kayac.com/contest/2026tokyo/challenge/1) · [KAYAC の実装解説](https://techblog.kayac.com/dive-to-anybatross)

Perl の候補は `perl code.pl` 相当でテストし、追加の起動オプションが要る場合はソースの shebang に入れてバイト数を測る。ローカルで成功して本番で失敗した場合は、版差、WASI 上のモジュール、数値幅・文字エンコーディング、実行時間、標準出力の空白を順に調べる。 [KAYAC の実装解説](https://techblog.kayac.com/dive-to-anybatross) · [Perl の起動オプション](https://perldoc.perl.org/5.40.1/perlrun)
