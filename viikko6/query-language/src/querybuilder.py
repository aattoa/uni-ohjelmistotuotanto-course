from matchers import *

class QueryBuilder:
    def __init__(self, callback = All):
        self._callback = callback

    def negate(self):
        return QueryBuilder(lambda: Not(self._callback()))

    def plays_in(self, team):
        return QueryBuilder(lambda: And(self._callback(), PlaysIn(team)))

    def has_at_least(self, value, attr):
        return QueryBuilder(lambda: And(self._callback(), HasAtLeast(value, attr)))

    def has_fewer_than(self, value, attr):
        return QueryBuilder(lambda: And(self._callback(), HasFewerThan(value, attr)))

    def one_of(self, *builders):
        return QueryBuilder(lambda: Or(*map(QueryBuilder.build, builders)))

    def build(self):
        return self._callback()
