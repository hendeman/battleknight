import os
import sys
import requests
from module.bot.config import TOKEN, CHAT_ID
from module.bot.proxy_manage import ProxyManager, PROXY_FILE

_pm = ProxyManager(proxy_file=PROXY_FILE, check_interval=3600)


def _get_proxy():
    return _pm.load_proxy_from_file()


def _get_running_script():
    """Имя файла, который был запущен (точка входа)."""
    if sys.argv and sys.argv[0]:
        return os.path.basename(sys.argv[0])
    return "<unknown>"


def send_tg(text: str, chat_id: int = CHAT_ID, include_script: bool = True) -> bool:
    """
    Отправляет сообщение в Telegram.
    Если include_script=True (по умолчанию), добавляет префикс [имя_запущенного_скрипта].
    """
    if include_script:
        script = _get_running_script()
        text = f"[{script}]\n {text}"

    try:
        resp = requests.post(
            f"https://api.telegram.org/bot{TOKEN}/sendMessage",
            json={"chat_id": chat_id, "text": text[:4000]},
            proxies=_get_proxy(),
            timeout=10,
        )
        return resp.ok
    except Exception as e:
        print(f"send_tg failed: {e}", file=sys.stderr)
        return False