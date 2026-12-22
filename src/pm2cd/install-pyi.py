# K.NAKADA (kengo.nakada@gmail.com,kengo.nakada@mat.shimane-u.ac.jp)
"""実行中の Python に機器の DeviceProxy の戻り型を登録する。"""

import sys
from pathlib import Path


def main() -> None:
    """正規名と別名について、登録済みのクライアント型を更新する。"""
    if not __package__:
        sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

    from device_proxy_factory.make_pyi import update_device_stub
    from ese774_frame.clients.device_proxy import get_device_proxy_entry
    import pm2cd.server_fastapi  # 機器の既存の登録を読み込む。

    for name in ('PM2CD', 'pm2cd'):
        update_device_stub(name, get_device_proxy_entry(name))


if __name__ == "__main__":
    main()
