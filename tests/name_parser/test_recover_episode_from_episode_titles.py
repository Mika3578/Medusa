# coding=utf-8
"""Coverage for RecoverEpisodeFromEpisodeTitles and related anime paths."""
from __future__ import unicode_literals

import pytest

from medusa.name_parser.guessit_parser import guessit


def test_season_folder_keeps_absolute_style_episode_after_subtitle():
    """Season folders must not drop ``Title - Subtitle - 12`` episode identity."""
    release = (
        "JoJo's Bizarre Adventure (2012)/Season 02/"
        "[HorribleSubs] JoJo's Bizarre Adventure - Stardust Crusaders - 12 [1080p].mkv"
    )
    result = guessit(release, options={'show_type': 'anime'}, cached=False)

    assert result.get('title') == "JoJo's Bizarre Adventure"
    assert result.get('season') == 2
    assert result.get('episode') == 12
    assert result.get('alternative_title') == 'Stardust Crusaders'


@pytest.mark.parametrize('release', [
    'Show Name - 1984.mkv',
    'Show Name - 2025.mkv',
    'Show Name - ².mkv',
])
def test_recover_does_not_promote_ambiguous_numeric_titles(release):
    """Lone year-like or non-ASCII digit titles must not become episodes."""
    result = guessit(release, cached=False)
    assert 'episode' not in result


def test_recover_ignores_non_ascii_digit_title_under_season_folder():
    """A Unicode digit such as ``²`` must not reach ``int()`` and abort parsing."""
    result = guessit('Show Name/Season 2/Show Name - Pilot - ².mkv', cached=False)
    assert result.get('title') == 'Show Name'
    assert result.get('season') == 2
    assert 'episode' not in result
    assert 'absolute_episode' not in result


def test_recover_does_not_steal_existing_episode_for_numeric_title():
    """An already identified episode keeps a trailing numeric title as title text."""
    result = guessit('Movie.Name.S01E01 - 1984.mkv', cached=False)
    assert result.get('season') == 1
    assert result.get('episode') == 1
