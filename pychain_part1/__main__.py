"""
実行方法:
    uv run -m pychain_part1
"""

from .block import Block
from .blockchain import Blockchain
from constants import HASH_ZERO


def mine_block():
    """
    【課題1-1】基本的なマイニングの動作確認

    以下のブロックに対してマイニングを行い，求めた nonce およびハッシュ値 block_hash を表示せよ。

    block = Block(
        index=0,
        timestamp=0,
        message="uec",
        prev_block_hash=HASH_ZERO,
    )
    """


def various_difficulty():
    """
    【課題1-2】難易度によるマイニング時間の観測

    様々な難易度 (1 ~ 7 程度) に対し，マイニングにかかる時間を観測せよ。
    また，マイニングによって求めた nonce，およびハッシュ値 block_hash を表示せよ。
    なお，ブロックの内容 (message等) は任意でよい。
    """


def append_blocks():
    """
    【課題1-3】ブロックのチェーンへの追加

    複数のブロックを append_block メソッドを用いてチェーンに追加し，
    追加後の全ブロックの内容を表示せよ。
    """


def append_unmined_block():
    """
    【課題1-4】マイニングを行っていないブロックの追加

    マイニングを行っていないブロックを追加しようとすると，エラーが発生することを確認せよ。
    """


def modify_block():
    """
    【課題1-5】ブロックチェーンの改ざん検出

    課題1-3と同様に複数のブロックをチェーンに追加し，verify() メソッドを実行せよ。
    その後，チェーンのいずれかのブロックのデータ（message等）を変更し，
    再度 verify() メソッドを実行し，改ざんが検出されることを確認せよ。
    """


if __name__ == "__main__":
    mine_block()
    various_difficulty()
    append_blocks()
    append_unmined_block()
    modify_block()
