from pathlib import Path

from config import CONTEXT_FILE


class ContextLoader:

    def load(self) -> str:
        path = Path(CONTEXT_FILE)

        if not path.exists():
            return ''

        return path.read_text(encoding='utf-8')