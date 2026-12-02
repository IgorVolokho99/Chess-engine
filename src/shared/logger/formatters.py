"""Implementations of formatters."""

import json
import logging
from datetime import UTC, datetime


class JsonFormatter(logging.Formatter):
    """Formater for json-logs."""

    def format(self, record: logging.LogRecord) -> str:
        """Define data and it's format for json-logs.

        Args:
            record (logging.LogRecord): standart object of record.

        Returns:
            str: str-introduction of log.

        """
        data = {
            "timestamp": datetime.fromtimestamp(
                record.created, tz=UTC,
            ).isoformat(),
            "level": record.levelname,
            "logger": record.name,
            "message": record.getMessage(),
            "module": record.module,
            "function": record.funcName,
            "line": record.lineno,
        }

        if record.exc_info:
            data["exception"] = self.formatException(record.exc_info)

        return json.dumps(data, ensure_ascii=False)
