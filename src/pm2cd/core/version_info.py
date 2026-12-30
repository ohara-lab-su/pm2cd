import re
from dataclasses import dataclass


# VER? 応答を解析し、ファームウェア版・日付・装置型式を保持する。

@dataclass(frozen=True, eq=False, init=False)
class VersionInfo:
    """``VER?`` 応答を解析して保持する。"""

    raw: str

    _VERSION_PATTERN = re.compile('^\\d+(?:\\.\\d+)+$')
    _DATE_PATTERN = re.compile('^\\d{2,4}[-/]\\d{1,2}[-/]\\d{1,2}$')

    def __init__(self, raw: str):
        normalized = ""
        version = ""
        date = ""
        model = ""

        if isinstance(raw, str):
            # 空白数の揺れを吸収してから、版、日付、型式の順に読む。
            parts = raw.split()
            if parts and self._VERSION_PATTERN.fullmatch(parts[0]):
                normalized = " ".join(parts)
                version = parts[0]
                if len(parts) >= 2 and self._DATE_PATTERN.fullmatch(parts[1]):
                    date = parts[1]
                    model = " ".join(parts[2:])
                else:
                    model = " ".join(parts[1:])

        object.__setattr__(self, "raw", normalized)
        object.__setattr__(self, "_version", version)
        object.__setattr__(self, "_date", date)
        object.__setattr__(self, "_model", model)

    @property
    def version(
        self,
    ):
        """version を返す。"""
        return self._version

    @property
    def date(
        self,
    ):
        """date を返す。"""
        return self._date

    @property
    def model(
        self,
    ):
        """model を返す。"""
        return self._model

    def is_valid(self) -> bool:
        """有効なバージョン番号を読めたかを返す。"""
        return bool(self._version)

    def normalized_model(
        self,
    ) -> str:
        return re.sub('[^A-Z0-9]', '', self._model.upper())

    def is_pm2cd(self) -> bool:
        """取得した型式が PM2CD 系列かを返す。"""
        if not self.is_valid():
            return False
        if self.normalized_model not in {'PMXC06A', 'PM2C06A', 'PM2CD'}:
            return False
        return True

    def __str__(
        self,
    ) -> str:
        return self.raw

    def __repr__(
        self,
    ) -> str:
        return (
            f"VersionInfo(version={self._version!r}, "
            f"date={self._date!r}, model={self._model!r}, "
            f"is_valid={self.is_valid()!r})"
        )

def main() -> None:
    """VersionInfo の解析例を実行する。

    Returns:
        None。
    """
    raw = "2.00 19-02-14 PMXC-06A"
    value = VersionInfo(raw)

    print(f'raw={value.raw!r}')
    print(f'version={value.version!r}')
    print(f'date={value.date!r}')
    print(f'model={value.model!r}')
    print(f'normalized_model={value.normalized_model!r}')
    print(f'is_pm2cd={value.is_pm2cd()}')
    print(f'is_valid={value.is_valid()}')


if __name__ == '__main__':
    main()
