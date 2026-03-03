import logging
from pathlib import Path
from typing import NamedTuple, Literal
from collections.abc import Iterable, Generator

# ReturnType: TypeAlias = list[str] | FileNotFoundError | None

logging.basicConfig(
    level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger(__name__)


class FileResult(NamedTuple):
    status: Literal[0, -1]  # 0/True for success, -1/False for error case
    data: Iterable[str]  # Generator[str, None, None] prevents memory overload
    err: str | None


def stream_file_lines(path: Path) -> Generator[str, None, None]:
    """A generator that yields one by one to save memory."""
    with path.open("r", encoding="utf-8") as f:
        for line in f:
            yield line.rstrip()


def get_file_contents(file_path: str) -> FileResult:
    path = Path(file_path)
    try:
        if path.is_dir():
            return FileResult(status=-1, data=[], err="IsADirectoryError")

        return FileResult(status=0, data=stream_file_lines(path), err=None)
    except FileNotFoundError:
        return FileResult(status=-1, data=[], err="FileNotFoundError")
    except PermissionError:
        return FileResult(status=-1, data=[], err="PermissionError")
    except Exception as e:
        logger.critical(f"Unexpected error reading the file from {path}")
        return FileResult(status=-1, data=[], err=type(e).__name__)


def main():

    file_path_input: str = input("Enter the file path: ")  # "./abc.txt"

    contents = get_file_contents(file_path_input)

    if contents.status < 0:
        print(f"Failed to read the file at {file_path_input}, {contents.err}")

    print("\n--- Processing File ---")

    for line in contents.data:
        print(f"Content: {line}")


if __name__ == "__main__":
    main()
