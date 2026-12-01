# code-golf-skill

Anybatross など、標準入力と標準出力を使うコードゴルフ向けの Codex スキルです。Perl でテストを先に作り、通った初稿をすぐ共有してから、制限時間内で短縮を続けます。

このリポジトリを作業ディレクトリとして開き、`$code-golf` に問題文または URL と締切を添えて依頼してください。 [スキルの手順](.agents/skills/code-golf/SKILL.md)

候補のバイト数と標準出力を比較するチェッカーは、Perl と Python 3 の標準ライブラリで動きます。

```sh
python3 .agents/skills/code-golf/scripts/check.py cases.json s001.pl s002.pl
```

[Perl の短縮技法](.agents/skills/code-golf/references/perl.md) · [Anybatross の運用](.agents/skills/code-golf/references/anybatross.md) · [検証記録](docs/validation.md) · [初期プロンプト](docs/initial-prompt.md)
