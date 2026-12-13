import pytest
import sys
import subprocess
from orchestration.process_runner import ProcessStatus, run_process

def test_successful_execution():
    result = run_process([sys.executable, "-c", "print('helloooo')"])

    assert result.status is ProcessStatus.SUCCESS
    assert result.returncode == 0
    assert result.stdout.strip() == "helloooo"
    assert result.error is None

def test_nonzero_exit():

def test_standard_error():

def test_timeout():

def test_working_dir():

def test_missing_executable():
