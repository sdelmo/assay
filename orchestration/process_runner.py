## FSM harness for codex/claude
from enum import Enum, auto
from dataclasses import dataclass
from collections.abc import Sequence
from pathlib import Path
import subprocess
import time

class ProcessStatus(Enum):
    COMPLETED = auto()
    TIMED_OUT = auto()
    START_FAILED = auto()
    TERMINATED = auto()

@dataclass(frozen=True, slots=True)
class ProcessResult:
    command: tuple[str, ...]
    status: ProcessStatus
    returncode: int | None
    stdout: str
    stderr: str
    duration_seconds: float
    error: str | None

def run_process(
        command: Sequence[str],
        *,
        cwd: Path | None = None,
        timeout: float = 60.0,
) -> ProcessResult:

    if isinstance(command, str):
        raise TypeError("command must be a sequence of strings, not a single string")

    argv = tuple(command)

    start = time.monotonic()

    try:
        proc = subprocess.run(
            argv,
            capture_output=True,
            text=True,
            timeout=timeout,
            stdin=subprocess.DEVNULL,
        )
    except subprocess.TimeoutExpired as e:
        return ProcessResult(
            command = argv,
            status = ProcessStatus.TIMED_OUT,
            returncode = None,
            stdout=_as_text(e.stdout),
            stderr=_as_text(e.stderr),
            duration_seconds=time.monotonic() - start,
            error = f"timed out after {timeout}s",
        )

    except OSError as e:
        return ProcessResult(
            command=argv,
            status = ProcessStatus.START_FAILED,
            returncode = None,
            stdout="",
            stderr="",
            duration_seconds=time.monotonic() - start,
            error = str(e)
        )

    status = (
        ProcessStatus.COMPLETED if proc.returncode == 0 else ProcessStatus.TERMINATED
    )
    # result.stdout
    # result.stderr
    # result.returncode
    return ProcessResult(
        command=argv,
        status=status,
        returncode=proc.returncode,
        stdout=proc.stdout,
        stderr=proc.stderr,
        duration_seconds=time.monotonic() - start,
        error=None,
    )

def _as_text(value: bytes | str | None) -> str:
    if value is None:
        return ""
    if isinstance(value, bytes):
        return value.decode(errors="replace")
    return value
