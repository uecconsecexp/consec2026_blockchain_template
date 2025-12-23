# コンテンツセキュリティ実験 1 周目: ブロックチェーン実装

本実験では，Pythonを使って簡単なブロックチェーン（PyChain）を実装します。
**穴埋め形式**でコードを完成させながら，ブロックチェーンの基本的な仕組みを学びます。

## 本実験の構成

本実験は2つのパートに分かれています：

- [**Part1: ブロックチェーンの基礎(必須課題)**](./docs/pychain_part1.md): 好きなメッセージをブロックチェーンに記録する仕組みを構築
- [**Part2: アカウントと署名 (任意課題)**](./docs/pychain_part2.md): メッセージに電子署名を付与し，署名の検証機能を追加

また，余力がある人向けに[発展課題](./docs/pychain_adv.md)を用意しています。

課題提出のフォーマットは [この資料](./docs/submission_guide.md) を参照して下さい。

## 事前準備

本実験では，Git と[uv](https://github.com/astral-sh/uv)を利用します。
IEDへのインストール方法や基本的な使い方はuvの参考資料を参照して下さい。

次のコマンドをターミナルで実行し，本レポジトリを取得して下さい。

```bash
git clone https://github.com/uecconsecexp/consec2025_blockchain_template.git
```

そのままでも支障はありませんが，テンプレートのフォルダ名は `mv` コマンドでわかりやすいものに変えましょう。

```bash
mv consec2025_blockchain_template consec2025_blockchain
```

次のコマンドを実行し，依存パッケージおよび仮想環境の構築をして下さい。

```bash
cd consec2025_blockchain
uv sync
```

## 基本コマンド

`__main__.py`ファイルの実行 (例: part1)

```bash
# 必ずプロジェクトのルートディレクトリから実行すること
uv run -m pychain_part1
```

パッケージの追加

```bash
uv add <パッケージ名>
```

## 参考資料

- [Bitcoin Whitepaper](https://bitcoin.org/bitcoin.pdf)
- [Ethereum Whitepaper](https://ethereum.org/en/whitepaper/)
- Python ecdsa ライブラリ: https://github.com/tlsfuzzer/python-ecdsa
