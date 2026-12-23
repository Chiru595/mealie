from mealie.services.parser_services.brute.process import parse_fraction


def test_deja_example() -> None:
    assert parse_fraction("1/2") == 0.5
