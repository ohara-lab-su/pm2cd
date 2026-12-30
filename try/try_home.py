import time

from pm2cd.pm2cd_ctrl import PM2CD

# from pm2cd.pm2cd_single import PM2CDsingle as PM2CD
from x_logger import XLogger

IP_ADDRESS = "10.170.10.62"
PORT = 7777
TIMEOUT_SEC = 3.0
MOTOR = 0
MOTION_TIMEOUT_SEC = 30.0
ENABLE_HOME_TESTS = False


def main():
    logger = XLogger(log_level="DEBUG")
    # ctrl = PM2CD(ip_address=IP_ADDRESS, port=PORT, timeout_sec=TIMEOUT_SEC)
    ctrl = PM2CD(
        ip_address=IP_ADDRESS,
        port=PORT,
        timeout_sec=TIMEOUT_SEC,
        logger=logger,
    )
    try:
        if not ENABLE_HOME_TESTS:
            print(f"[PASS] {'home'}: {'SKIP'}")
        else:
            # ctrl.emergency_stop_all()
            ctrl.stop()
            time.sleep(0.05)
            ctrl.remote()
            status = ctrl.get_status(MOTOR)
            if status is None:
                raise AssertionError("STS?応答を取得できません")
            if status.remote_local != "R":
                raise AssertionError(f"REMOTEへ移行していません: {status.raw!r}")
            if status.is_busy():
                raise AssertionError(f"motor {MOTOR} が停止していません")
            ctrl.home(MOTOR)
            ctrl.wait_for_complete(MOTOR, timeout_sec=MOTION_TIMEOUT_SEC)
            print(f"[PASS] {'home'}: {'OK'}")
    finally:
        try:
            ctrl.emergency_stop_all()
        finally:
            ctrl.close()


if __name__ == "__main__":
    main()
