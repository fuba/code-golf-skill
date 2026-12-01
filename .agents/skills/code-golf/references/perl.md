# Perl の短縮技法

## 入力の読み方を選ぶ

- 行を独立に処理できるときは `while(<>){...}` や `print uc for<>` を試す。引数のない `<>` は標準入力を読む。後置 `for<>` はリスト文脈で全行を読み込む。入力の最大量が大きければ `while(<>)` で逐次処理する。後者の条件では Perl が定義済みかどうかを確認するため、改行のない最終行が `0` でも処理される。 [Perl の入出力演算子](https://perldoc.perl.org/5.40.1/perlop#I%2FO-Operators)
- 全体をスカラーで処理するときは `undef$/;$_=<>`。別の箇所で `$/` を使うなら、変更範囲を絞る。空白区切りは `split` が既定で `$_` を空白で分割するため、区切り文字の連続や先頭空白の扱いが仕様に合うかを確認する。 [`$/` の仕様](https://perldoc.perl.org/5.40.1/perlvar#%24%2F) · [`split` の仕様](https://perldoc.perl.org/5.40.1/functions/split)
- `#!perl -p` は各行で処理した `$_` を出力し、`-n` は行ループだけを作る。`-l` は行末の除去と `print` 時の改行、`-a` は `@F` への分割で使える。フラグを付けた shebang 全体の長さと、本文から省けるバイト数を比較する。 [Perl の起動オプション](https://perldoc.perl.org/5.40.1/perlrun#Command-Switches)

## 1 回の処理にまとめる

- 文字集合の出現数には `y/aeiou//`。対象は既定で `$_`。同じ行を変形しつつ変換数も取り出せるので、重み付きの集計は文字を別の文字に写して次の集計に合流させられるか考える。範囲表記は対象集合が連続するときに使う。 [Perl の変換演算子](https://perldoc.perl.org/5.40.1/perlop) · [Anybatross 2025 講評](https://techblog.kayac.com/anybatross2025-editorial)
- `/./g` のリスト文脈で文字を取り出し、隣接ペアの重なりが要るときは `/(?=(..))/g`。置換しつつ置換数を利用するなら `s///g`、変換後の文字列を式として使うなら `s///gr` を試す。フィールドの空白や改行をまたいでよいか確認する。 [Perl のパターンマッチと置換](https://perldoc.perl.org/5.40.1/perlop)
- `$n+=...` の結果をそのまま出力や添字に使う。累積値や頻度は初期値の省略を試せる。未定義値をそのまま表示する経路では、必要な `0` を明示する。ハッシュによる集計で同率順が必要なら、最初の出現順を配列などに残す。 [Perl の演算子と文脈](https://perldoc.perl.org/5.40.1/perlop) · [`keys` の順序](https://perldoc.perl.org/5.40.1/functions/keys)
- 小さい連続値域は配列添字や `substr` で表引きし、真偽値は `vec` でビットに詰める案も試す。既定値が多ければ例外だけを表に入れる。桁や文字コードで結果が決まるなら、`ord` から計算する式とも長さを比べる。添字や剰余を使う案は、負数、最小値、最大値で確かめる。 [`substr` の仕様](https://perldoc.perl.org/5.40.1/functions/substr) · [`vec` の仕様](https://perldoc.perl.org/5.40.1/functions/vec) · [`ord` の仕様](https://perldoc.perl.org/5.40.1/functions/ord)

## 出力と字句を詰める

- 末尾の改行は文字列中に直接書くと `\n` より 1 バイト短い。複数の `print` で同じ改行を付けるなら出力レコード区切り `$\`、リストの区切りには `$,`、配列を文字列に展開する場合は `$"` を比較する。`$/` を改行文字列として流用できるのは値が既定のままの場合。 [Perl の特殊変数](https://perldoc.perl.org/5.40.1/perlvar) · [Anybatross 2025 講評](https://techblog.kayac.com/anybatross2025-editorial)
- 末尾セミコロン、短い後置 `if` / `for`、一文字変数、空白の削除は最後に試す。`print` の引数、比較、代入、カンマを詰めたときは結合順序とスカラー・リスト文脈を確認する。`say` などバージョン宣言で有効になる機能は宣言込みで数える。 [Perl の優先順位](https://perldoc.perl.org/5.40.1/perlop) · [Perl の機能バンドル](https://perldoc.perl.org/5.40.1/feature)
- 文字単位の問題では、入力バイト、Unicode コードポイント、書記素クラスタのどれを数えるか確認する。妥当な UTF-8 が保証される場合の標準入出力には `use open qw(:std :utf8);` が使える。shebang の `-C` は起動時の引数にも必要なため、通常のファイル実行では `open` や `binmode` を使う。`use utf8` はソース中の UTF-8 リテラルに効く。全角文字と結合文字が仕様範囲に入るなら両方をテストする。 [`open` プラグマ](https://perldoc.perl.org/5.40.1/open) · [`-C` の仕様](https://perldoc.perl.org/5.40.1/perlrun) · [Perl の Unicode 対応](https://perldoc.perl.org/5.40.1/perluniintro)
