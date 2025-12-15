from ecdsa.util import PRNG
from ecdsa import SigningKey, SECP256k1, VerifyingKey


class Account:
    """
    アカウントを管理するクラス

    Attributes:
        sk: 秘密鍵 (署名鍵)
        address (20byteの16進数文字列): アカウントアドレス
    """

    def __init__(self, seed: int):
        """
        アカウントを初期化

        シード値から確定的に秘密鍵 sk を生成し，公開鍵 vk とアドレス address を導出

        Args:
            seed: 秘密鍵生成用のシード値
        """

        self.sk: SigningKey = SigningKey.generate(
            curve=SECP256k1, entropy=PRNG(seed.to_bytes())
        )
        self.address: str = Account.pubkey_to_address(vk=self.sk.get_verifying_key())

    @staticmethod
    def pubkey_to_address(vk: VerifyingKey) -> str:
        """
        公開鍵 (検証鍵) からアドレスを生成

        公開鍵のバイト文字列でエンコードした値をSHA3-256でハッシュ化し，
        その末尾20バイトをアドレスとする

        ヒント: バイト文字列のエンコードには .to_string() メソッドが利用可能

        Args:
            vk: 公開鍵

        Returns:
            str (20byteの16進数文字列): アドレス
        """

        # TODO

    def sign(self, msg: str) -> str:
        """
        メッセージ msg に署名

        秘密鍵 sk を用いてメッセージに対する署名を生成

        Args:
            msg: 対象のメッセージ

        Returns:
            str (16進数文字列): 署名
        """

        # TODO

    @staticmethod
    def verify_signature(msg: str, sig: str, signer_address: str) -> bool:
        """
        メッセージ msg, 署名者 signer に対する署名 sig を検証

        署名から公開鍵を復元し，復元された公開鍵から生成されるアドレスが
        指定された署名者のアドレスと一致するか確認

        ヒント: 公開鍵リカバリ関数を利用

        Args:
            msg: 対象のメッセージ
            sig (16進数文字列): 検証する署名
            signer_address (20byteの16進数文字列): 署名者のアドレス

        Returns:
            bool: 署名が有効な場合 True，無効な場合 False
        """

        # TODO
