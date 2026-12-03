"""Implementations of logger."""

import logging
import sys
from logging.handlers import RotatingFileHandler
from pathlib import Path

from src.shared.logger.formatters import JsonFormatter


def setup_logging(
        level: int = logging.INFO,
        log_file_path: str = "logs/app.jsonl",
    ) -> None:
    """Define key settings for logger object.

    Args:
        level (int, optional): start level of logging;
        log_file_path (str, optional): path to file with logs.

    """
    log_path = Path(log_file_path)
    log_path.parent.mkdir(parents=True, exist_ok=True)

    stdout_handler = logging.StreamHandler(sys.stdout)
    stdout_handler.setFormatter(
            logging.Formatter(
                    "%(asctime)s | %(levelname)-8s | %(name)s | %(message)s",
            ),
    )

    file_handler = RotatingFileHandler(
            filename=log_path,
            maxBytes=10*1024*1024,
            encoding="utf-8",
    )
    file_handler.setFormatter(JsonFormatter())

    logging.basicConfig(
            level=level,
            handlers=[stdout_handler, file_handler],
            force=True, # What does this paramtr mean?
    )
