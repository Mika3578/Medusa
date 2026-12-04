# coding=utf-8
"""Tests for the rebulk Match tags isolation patch (lib/guessit/monkeypatch.py)."""
from __future__ import unicode_literals

import copy

from medusa.name_parser import guessit_parser as sut
from medusa.name_parser.parser import InvalidNameException, NameParser

import guessit
from guessit.api import GuessItApi, GuessitException
from mock.mock import Mock
import pytest
from rebulk.match import Match
from rebulk.pattern import FunctionalPattern


EXPECTED_TITLE = '42, la réponse à presque tout'
# Expected title present in three path parts, two of them with a year in a group:
# PreferTitleWithYear tags two of the three expected-title matches.
RELEASE = (
    '/tv/42, la réponse à presque tout (2021)/42, la réponse à presque tout S02/'
    '42, la réponse à presque tout - 2x28 - Comment tout se termine-t-il '
    '(N. Nau BR 2022) - ARTE 2023-03-26 (28m19s) [1024x576]'
)


def test_matches_from_same_pattern_have_own_tags():
    tags = ['expected', 'title']
    first = Match(0, 1, tags=tags)
    second = Match(1, 2, tags=tags)

    first.tags.append('equivalent-ignore')

    assert ['expected', 'title'] == tags
    assert ['expected', 'title'] == second.tags


def test_copied_match_has_own_tags():
    original = Match(0, 1, name='title', tags=['title'])
    clone = copy.copy(original)

    clone.tags.append('equivalent-ignore')

    assert ['title'] == original.tags
    assert ['title', 'equivalent-ignore'] == clone.tags
    assert (0, 1, 'title') == (clone.start, clone.end, clone.name)


def test_expected_title_in_several_folders_does_not_crash(monkeypatch):
    monkeypatch.setattr(sut, 'get_expected_titles', Mock(return_value=[EXPECTED_TITLE]))

    result = sut.guessit(RELEASE, cached=False)

    assert EXPECTED_TITLE == result['title']
    assert 2 == result['season']
    assert 28 == result['episode']
    assert 'Comment tout se termine-t-il' == result['episode_title']


def test_tags_do_not_leak_into_later_guesses():
    api = GuessItApi()
    options = {'type': 'episode', 'expected_title': ['Show 42']}

    for release in ('Show 42 (2021)/Show 42 S01E01 (2021).mkv', 'Show 42 S01E02.mkv'):
        api.guessit(release, options=options)

    expected_title_patterns = [
        pattern for pattern in api.rebulk.effective_patterns(None)
        if isinstance(pattern, FunctionalPattern) and pattern.name == 'title'
    ]
    assert expected_title_patterns
    for pattern in expected_title_patterns:
        assert ['expected', 'title'] == pattern.match_options['tags']


def test_guessit_internal_error_is_an_invalid_name(monkeypatch):
    error = GuessitException('release-name', {})
    monkeypatch.setattr(guessit, 'guessit', Mock(side_effect=error))

    with pytest.raises(InvalidNameException):
        NameParser()._parse_string('release-name')
