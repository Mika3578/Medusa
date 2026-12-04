#!/usr/bin/env python
"""
Monkeypatch initialisation functions

Medusa downstream patches that must survive GuessIt renewals are documented in
``lib/readme.md``. Prefer applying GuessIt behavior fixes from
``medusa.name_parser.rules`` when import-order allows; keep only patches that
must run during ``import guessit`` here.
"""

from __future__ import annotations

from collections import OrderedDict
from functools import wraps
from typing import Any

from rebulk.match import Match


def monkeypatch_rebulk() -> None:
    """Monkeypatch rebulk classes"""

    @property  # type: ignore[misc]
    def match_advanced(self: Match) -> OrderedDict[str, Any]:
        """
        Build advanced dict from match
        :param self:
        :return:
        """

        ret: OrderedDict[str, Any] = OrderedDict()
        ret["value"] = self.value
        if self.raw:
            ret["raw"] = self.raw
        ret["start"] = self.start
        ret["end"] = self.end
        return ret

    Match.advanced = match_advanced  # type: ignore[attr-defined]

    # Defend against shared-list mutation: a config pattern declaring a list value
    # (e.g. edition "ultimate-collector'?s?-edition" -> ["Ultimate", "Collector"])
    # hands the *same* list object to every match. Matches.to_dict aliases that
    # list into its result and appends sibling values to it in place, which mutates
    # the shared config list and leaks into later guesses. Returning a fresh copy
    # of list values keeps the config immutable. See guessit-io/guessit#822.
    _rebulk_value = Match.value  # the original property (preserves formatter logic)

    def value_getter(self: Match) -> Any:
        value = _rebulk_value.fget(self)  # type: ignore[attr-defined]
        return list(value) if isinstance(value, list) else value

    Match.value = property(  # type: ignore[method-assign,assignment]
        value_getter,
        _rebulk_value.fset,  # type: ignore[attr-defined]
        _rebulk_value.fdel,  # type: ignore[attr-defined]
    )

    # Give every match its own tags list. A pattern hands the *same* ``tags`` list
    # (from its match kwargs) to every match it creates, and ``copy.copy(match)``
    # shares it too, while rules such as AppendTags/RemoveTags mutate
    # ``match.tags`` in place. A shared list then desynchronizes the tag index of
    # Matches (``list.remove(x): x not in list`` when a sibling match is removed)
    # and leaks tags into the pattern, hence into every later guess.
    _rebulk_match_init = Match.__init__

    @wraps(_rebulk_match_init)
    def match_init(self: Match, *args: Any, **kwargs: Any) -> None:
        _rebulk_match_init(self, *args, **kwargs)
        self.tags = list(self.tags)

    def match_copy(self: Match) -> Match:
        clone = Match.__new__(type(self))
        clone.__dict__.update(self.__dict__)
        clone.tags = list(self.tags)
        return clone

    Match.__init__ = match_init  # type: ignore[method-assign]
    Match.__copy__ = match_copy  # type: ignore[attr-defined]
