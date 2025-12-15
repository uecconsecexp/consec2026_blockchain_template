from .block import Block
from .exceptions import *
from constants import HASH_ZERO

import time


class Blockchain:
    """
    ブロックチェーンを管理するクラス

    Attributes:
        blocks: ブロックのリスト (チェーン)
        difficulty: マイニングの難易度
    """

    def __init__(self, difficulty: int = 4):
        """
        ブロックチェーンを初期化

        Args:
            difficulty: マイニングの難易度 (デフォルトは4)
        """

        self.blocks: list[Block] = []
        self.difficulty = difficulty

        # Genesis Block (最初のブロック) を作成
        genesis = Block(
            index=0,
            timestamp=int(time.time()),
            message="",
            prev_block_hash=HASH_ZERO,
        )
        self.blocks.append(genesis)

    def get_latest_block(self) -> Block:
        """
        最新のブロックを取得

        Returns:
            Block: 最新のブロック
        """

        # TODO

    def meets_difficulty(self, block: Block) -> bool:
        """
        ブロックが難易度の条件を満たすか検証

        難易度はブロックの block_hash の先頭 difficulty 桁が 0 であるかで判定
        例: difficulty=4の場合，block_hashは "0x0000" で始まる必要がある

        Args:
            block: 検証するブロック

        Returns:
            bool: 条件を満たす場合 True，そうでない場合 False
        """

        # TODO

    def mine_block(self, block: Block, max_nonce: int = 1 << 32) -> Block:
        """
        ブロックをマイニング

        nonce を0から max_nonce まで順に試していき，難易度を満たす block_hash が見つかるまで繰り返す

        Args:
            block: マイニングするブロック
            max_nonce: 試行する最大nonce値（Noneの場合は2^32）

        Returns:
            mined_block: マイニングされたブロック

        Raises:
            NonceNotFoundException: max_nonce まで試しても nonce が見つからない場合
        """

        # マイニング用のブロック
        mined_block = Block(
            index=block.index,
            timestamp=block.timestamp,
            message=block.message,
            prev_block_hash=block.prev_block_hash,
            nonce=0,
        )

        # TODO

    def append_block(self, block: Block) -> None:
        """
        ブロックをチェーンに追加

        対象ブロックの正当性を検証してからチェーンに追加
        検証項目:
        - ブロック番号が連続しているか
        - タイムスタンプが前のブロックのタイムスタンプ「以降」になっているか
        - 前のブロックのハッシュ値が正しいか
        - 難易度を満たしているか (マイニングを行ったか)

        Args:
            block: 追加するブロック

        Raises:
            InvalidBlockNumberException: ブロック番号が連番になっていない場合
            InvalidTimestampException: タイムスタンプが過去の時刻になっている場合
            InvalidPrevBlockHashException: 前のブロックのハッシュ値が不正な場合
            DoesNotMeetDifficultyException: ブロックが難易度の条件を満たしていない場合
        """

        # TODO

    def verify(self) -> bool:
        """
        ブロックチェーンが改ざんされていないか検証

        Index=0以降の全ブロックに対して以下を検証：
        - ブロック番号 index が連続しているか
        - 前のブロックのハッシュ値 prev_block_hash が正しいか
        - 難易度を満たしているか

        Returns:
            bool: チェーンが正当な場合 True，改ざんが検出された場合 False
        """

        # TODO
