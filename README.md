# codcat

Codon で書いた `cat` CLI です。

## 実行

```bash
make run file.txt
make run file1.txt file2.txt
make run -- -n file.txt
make run -- -A file.txt
```

ビルド済みバイナリを使う場合はこれ。

```bash
./codcat file.txt
```

## 主なオプション

| オプション | 説明 |
|---|---|
| `-n`, `--number` | すべての行に番号を振る |
| `-b`, `--number-nonblank` | 空行を除いて番号を振る |
| `-s`, `--squeeze-blank` | 連続する空行を 1 行にまとめる |
| `-E`, `--show-ends` | 行末に `$` を表示する |
| `-T`, `--show-tabs` | TAB を `^I` に置き換える |
| `-v`, `--show-nonprinting` | 非表示文字を可視化する |
| `-A`, `--show-all` | `-vET` の組み合わせ |

## 開発セットアップ

前提: [uv](https://docs.astral.sh/uv/) と [Codon](https://docs.exaloop.io/codon/) がインストール済みであること。

```bash
make sync   # 開発用依存パッケージをインストール
```

## Makefile ターゲット一覧

| ターゲット | 説明 |
|---|---|
| `make run` | `codon run main.codon` で実行 |
| `make sync` | 開発用依存パッケージを `uv` でインストール |
| `make format` | `ruff format` で `build.py` をフォーマット |
| `make lint` | `ruff check` + `ty check` で `build.py` を静的解析 |
| `make build` | バージョン付きバイナリ `codcat` をビルド |
| `make test` | `pytest` でテストを実行 |
| `make check` | `lint` + `build` をまとめて実行 |
| `make clean` | ビルド成果物を削除 |

## プロジェクト構成

```
main.codon   # Codon ソースコード (cat 本体)
build.py     # バージョン付きバイナリのビルドスクリプト
pyproject.toml
Makefile
tests/       # pytest テスト
```
