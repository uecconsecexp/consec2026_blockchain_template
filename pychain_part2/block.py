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
        signer_address (20byteの16進数文字列): 署名者のアドレス
        signature (16進数文字列): メッセージに対する署名
        nonce: マイニングで求めた数値 (デフォルトは0)
    """

    index: int
    timestamp: int
    message: str
    prev_block_hash: str
    signer_address: str
    signature: str
    nonce: int = 0

    def block_hash(self) -> str:
        """
        ブロックのハッシュ値 block_hash を計算
        
        ブロックの内容をSHA3-256でハッシュ化
        
        ヒント: SHA3-256はhashlibライブラリで利用可能

        Returns:
            str (32byteの16進数文字列): ブロックのハッシュ値
        """

        obj = {
            "index": self.index,
            "timestamp": self.timestamp,
            "message": self.message,
            "prev_block_hash": self.prev_block_hash,
            "signer_address": self.signer_address,
            "signature": self.signature,
            "nonce": self.nonce,
        }
        # PART1と同様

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
    Signer: {self.signer_address}
    Signature: {self.signature}
    Nonce: {self.nonce}
    """
