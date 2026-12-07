
import re

from matchers import All, And, PlaysIn, HasAtLeast, HasFewerThan, Or


class _QueryParser:
    def __init__(self, query):
        if not isinstance(query, str):
            raise ValueError("Query must be a string")

        self._tokens = re.findall(r"\s*(>=|<=|==|!=|[<>]=?|=|[^\s<>=!]+)", query)
        self._position = 0

    def parse(self):
        if not self._tokens:
            raise ValueError("Query cannot be empty")

        matcher = self._parse_or()
        if self._position != len(self._tokens):
            raise ValueError("Unexpected token in query")

        return matcher

    def _parse_or(self):
        matchers = [self._parse_and()]

        while self._consume("or"):
            matchers.append(self._parse_and())

        if len(matchers) == 1:
            return matchers[0]

        return Or(*matchers)

    def _parse_and(self):
        matchers = [self._parse_condition()]

        while self._consume("and"):
            matchers.append(self._parse_condition())

        if len(matchers) == 1:
            return matchers[0]

        return And(*matchers)

    def _parse_condition(self):
        attribute = self._take()
        if attribute in {"and", "or"} or self._is_operator(attribute):
            raise ValueError("Expected a condition")

        operator = self._take()
        value = self._take()

        if attribute == "team":
            if operator != "=" or value in {"and", "or"} or self._is_operator(value):
                raise ValueError("Invalid team condition")

            return PlaysIn(value)

        if operator == ">=":
            matcher_type = HasAtLeast
        elif operator == "<":
            matcher_type = HasFewerThan
        else:
            raise ValueError("Invalid numeric condition operator")

        if not re.fullmatch(r"\d+", value):
            raise ValueError("Invalid numeric value")

        return matcher_type(int(value), attribute)

    def _take(self):
        if self._position == len(self._tokens):
            raise ValueError("Incomplete query")

        token = self._tokens[self._position]
        self._position += 1
        return token

    def _consume(self, token):
        if self._position < len(self._tokens) and self._tokens[self._position] == token:
            self._position += 1
            return True

        return False

    @staticmethod
    def _is_operator(token):
        return token in {">=", "<=", "==", "!=", ">", "<", "="}


class QueryBuilder:
    def __init__(self):
        self._matchers = []

    def plays_in(self, team):
        self._matchers.append(PlaysIn(team))
        return self

    def has_at_least(self, value, attr):
        self._matchers.append(HasAtLeast(value, attr))
        return self

    def has_fewer_than(self, value, attr):
        self._matchers.append(HasFewerThan(value, attr))
        return self

    def one_of(self, *matchers):
        self._matchers.append(Or(*matchers))
        return self

    def parse(self, query):
        matcher = _QueryParser(query).parse()
        self._matchers.append(matcher)
        return self

    def build(self):
        if not self._matchers:
            return All()

        return And(*self._matchers)
