import pytest

from player import Player
from query_builder import QueryBuilder


def test_parse_matches_exact_team():
    matcher = QueryBuilder().parse("team = XXX").build()

    assert matcher.test(Player("A", "XXX", 0, 0))
    assert not matcher.test(Player("B", "YYY", 0, 0))


def test_parse_matches_greater_than_or_equal_boundary():
    matcher = QueryBuilder().parse("goals >= 2").build()

    assert matcher.test(Player("A", "XXX", 2, 0))
    assert not matcher.test(Player("B", "XXX", 1, 0))


def test_parse_matches_strictly_less_than_boundary():
    matcher = QueryBuilder().parse("assists < 3").build()

    assert matcher.test(Player("A", "XXX", 0, 2))
    assert not matcher.test(Player("B", "XXX", 0, 3))


def test_parse_accepts_variable_whitespace():
    matcher = QueryBuilder().parse("  goals   >=   2  ").build()

    assert matcher.test(Player("A", "XXX", 2, 0))


def test_and_binds_more_tightly_than_or():
    matcher = QueryBuilder().parse(
        "team = XXX or goals >= 2 and assists < 3"
    ).build()

    assert matcher.test(Player("A", "XXX", 0, 3))
    assert matcher.test(Player("B", "YYY", 2, 2))
    assert not matcher.test(Player("C", "YYY", 2, 3))


def test_parse_supports_repeated_and_operators():
    matcher = QueryBuilder().parse(
        "goals >= 2 and assists < 3 and points >= 4"
    ).build()

    assert matcher.test(Player("A", "XXX", 2, 2))
    assert not matcher.test(Player("B", "XXX", 2, 3))


def test_parse_supports_repeated_or_operators():
    matcher = QueryBuilder().parse(
        "team = XXX or team = YYY or goals >= 5"
    ).build()

    assert matcher.test(Player("A", "YYY", 0, 0))
    assert matcher.test(Player("B", "ZZZ", 5, 0))
    assert not matcher.test(Player("C", "ZZZ", 0, 0))


@pytest.mark.parametrize(
    "query",
    [
        "",
        "   ",
        "goals >=",
        "team =",
        "goals >= 2 and",
        "or goals >= 2",
        "goals > 2",
        "goals >= nope",
    ],
)
def test_parse_rejects_malformed_queries(query):
    with pytest.raises(ValueError):
        QueryBuilder().parse(query)


def test_failed_parse_does_not_change_builder():
    builder = QueryBuilder().plays_in("XXX")

    with pytest.raises(ValueError):
        builder.parse("goals >= 2 and")

    assert builder.build().test(Player("A", "XXX", 0, 0))
    assert not builder.build().test(Player("B", "YYY", 2, 0))


def test_parse_can_be_chained_with_existing_builder_methods():
    matcher = (
        QueryBuilder()
        .plays_in("XXX")
        .parse("goals >= 2")
        .has_fewer_than(4, "assists")
        .build()
    )

    assert matcher.test(Player("A", "XXX", 2, 3))
    assert not matcher.test(Player("B", "YYY", 2, 3))
    assert not matcher.test(Player("C", "XXX", 1, 3))
