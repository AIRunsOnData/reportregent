import pytest

from reportregent import __version__
from reportregent.cli import main


def test_runs_and_prints_version(capsys):
    assert main([]) == 0
    assert __version__ in capsys.readouterr().out


def test_version_flag(capsys):
    with pytest.raises(SystemExit) as exc:
        main(["--version"])
    assert exc.value.code == 0
    assert capsys.readouterr().out.strip() == f"reportregent {__version__}"
