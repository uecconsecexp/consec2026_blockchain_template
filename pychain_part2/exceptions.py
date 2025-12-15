class NonceNotFoundException(Exception):
    def __init__(self):
        super().__init__("nonceを見つけられませんでした")


class InvalidBlockNumberException(Exception):
    def __init__(self):
        super().__init__("ブロック番号が連番になっていません")


class InvalidTimestampException(Exception):
    def __init__(self):
        super().__init__("タイムスタンプが過去の時刻になっています")


class InvalidPrevBlockHashException(Exception):
    def __init__(self):
        super().__init__("prev_block_hashが前のブロックのハッシュ値と一致していません")


class InvalidSignatureException(Exception):
    def __init__(self):
        super().__init__("メッセージの署名が無効です")


class DoesNotMeetDifficultyException(Exception):
    def __init__(self):
        super().__init__("ブロックが難易度の条件を満たしていません")
