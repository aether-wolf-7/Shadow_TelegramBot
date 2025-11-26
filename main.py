import sys

from bot.telegram_bot import telegram_bot


def _configure_console_encoding() -> None:
    """Ensure stdout/stderr can render Unicode characters on Windows consoles."""
    for stream_name in ("stdout", "stderr"):
        stream = getattr(sys, stream_name, None)
        if not stream:
            continue

        if hasattr(stream, "reconfigure"):
            try:
                stream.reconfigure(encoding="utf-8", errors="replace")
                continue
            except Exception:
                pass

        buffer = getattr(stream, "buffer", None)
        if buffer is None:
            continue

        try:
            import io

            wrapper = io.TextIOWrapper(buffer, encoding="utf-8", errors="replace")
        except Exception:
            continue

        setattr(sys, stream_name, wrapper)


if __name__ == "__main__":
    _configure_console_encoding()
    telegram_bot()
    