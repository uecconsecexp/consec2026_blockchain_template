# 課題提出のフォーマット

課題提出の際，以下のようにファイル・フォルダを構成して下さい。

```
week1_{学籍番号}_{氏名}
|
├── pychain_part1
│   ├── __init__.py
│   ├── __main__.py
│   ├── block.py
│   ├── blockchain.py
│   └── exceptions.py
├── pychain_part2 (取り組んだ人)
│   ├── __init__.py
│   ├── __main__.py
│   ├── account.py
│   ├── block.py
│   ├── blockchain.py
│   └── exceptions.py
├── pychain_adv (取り組んだ人)
├── .gitignore
├── .python-version
├── constants.py
├── pyproject.toml
├── README.md
├── uv.lock
└── week1_report_{学籍番号番}_{氏名}.pdf
```

## 注意点

- `.venv` フォルダは必ず除外して下さい。容量オーバーとなり，提出できない可能性があります。
- 学籍番号 `1234567`，氏名 `電通 太郎` の場合，フォルダ名は `week1_1234567_電通太郎` となります。
- レポートの作成方法は任意ですが（Word, Latex, Markdownなど），必ずPDFに変換して下さい。
