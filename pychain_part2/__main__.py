"""
実行方法:
    uv run -m pychain_part2_sol
"""

import time
from .account import Account
from .block import Block
from .blockchain import Blockchain


def compute_address():
    """
    【課題2-1】いくつかのシード値に対し，生成されるアカウントの秘密鍵 sk, アドレス address を表示せよ。

    参考: seed=0の場合，アドレスは 0xc0ecfea0e3c7470a6e200624fbe1eef0b21f4408
    """


def signature_correctness():
    """
    【課題2-2】メッセージ "uec" を署名し，署名の検証 verify_signature が正しく動作するか確認せよ。
    """


def append_blocks_with_signature():
    """
    【課題2-3】複数の *署名付き* ブロックを append_block メソッドを用いてチェーンに追加し，
    追加後の全ブロックの内容を表示せよ。
    """


def append_block_with_forged_signature():
    """
    【課題2-4】signerと署名者が異なるメッセージのブロックを追加しようとすると，エラーが発生することを確認せよ。
    """


if __name__ == "__main__":
    compute_address()
    signature_correctness()
    append_blocks_with_signature()
    append_block_with_forged_signature()
