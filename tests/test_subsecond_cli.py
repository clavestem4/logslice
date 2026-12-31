from logslice.cli import parse_dt
from logslice.parser import parse_line


def test_subsecond_range_matches_log_precision():
    for sep in (" ", "T"):
        stamp = "2024-03-15" + sep + "14:22:05.123456"
        entry = parse_line(stamp + " INFO hello")
        assert entry.timestamp.microsecond == 123456
        assert parse_dt(stamp) == entry.timestamp
        assert parse_dt(stamp[:-1] + "5") < entry.timestamp


def test_cli_selects_single_microsecond(tmp_path, capsys):
    from logslice.cli import main

    log = tmp_path / "app.log"
    stamp = "2024-03-15T14:22:05.12345"
    log.write_text(f"{stamp}5 INFO early\n{stamp}6 INFO exact\n{stamp}7 INFO late\n")
    assert main([str(log), "--start", stamp + "6", "--end", stamp + "6"]) == 0
    output = capsys.readouterr().out
    assert "exact" in output
    assert "early" not in output and "late" not in output
