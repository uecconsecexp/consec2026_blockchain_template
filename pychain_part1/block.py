from dataclasses import dataclass
import datetime


@dataclass
class Block:
    """
    ブロックを表すデータクラス

    Attributes:
        index: ブロック番号 (0から始まる連番)
        timestamp: ブロック生成時刻 (UNIX形式, 秒単位)
        message: メッセージ
        prev_block_hash (32byteの16進数文字列): 前のブロックのハッシュ値
        nonce: マイニングで求めた数値 (デフォルトは0)
        
    補足: 16進数文字列は "0x" から始める
        例: "12ab" -> "0x12ab"
    """

    index: int
    timestamp: int
    message: str
    prev_block_hash: str
    nonce: int = 0

    def block_hash(self) -> str:
        """
        ブロックのハッシュ値 block_hash を計算
        
        ブロックの内容をSHA3-256でハッシュ化
        
        ヒント: SHA3-256はhashlibライブラリで提供

        Returns:
            str (32byteの16進数文字列): ブロックのハッシュ値
        """

        obj = {
            "index": self.index,
            "timestamp": self.timestamp,
            "message": self.message,
            "prev_block_hash": self.prev_block_hash,
            "nonce": self.nonce,
        }

        # TODO: `obj`をハッシュ化

    def __str__(self) -> str:
        """
        printのフォーマットを指定
        """

        return f"""
    Block #{self.index}
    Time: {datetime.datetime.fromtimestamp(self.timestamp)}
    Message: {self.message}
    Hash: {self.block_hash()}
    Prev: {self.prev_block_hash}
    Nonce: {self.nonce}
    """

