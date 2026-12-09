# coding=utf-8
"""Regressions for GuessIt 4.5.5 review findings that affect Medusa parsing."""
from __future__ import unicode_literals

from medusa.name_parser.guessit_parser import guessit


def test_parent_folder_year_keeps_filename_episode_without_season():
    """A year only in the parent folder must keep episode 12 and not invent S2019."""
    result = guessit('Show (2019)/Show - 12.mkv', cached=False)

    assert result.get('title') == 'Show'
    assert result.get('year') == 2019
    assert result.get('episode') == 12
    assert 'season' not in result


def test_explicit_year_season_marker_is_preserved():
    """``S2016E01`` remains a real year-based season."""
    result = guessit('Show.Name.S2016E01.mkv', cached=False)

    assert result.get('season') == 2016
    assert result.get('episode') == 1
    assert result.get('year') == 2016


def test_country_before_title_word_does_not_keep_opus_as_codec():
    """``US.Opus.2025`` must recover Opus as the title, not as audio_codec."""
    result = guessit('US.Opus.2025.mkv', cached=False)

    assert result.get('title') == 'Opus'
    assert result.get('year') == 2025
    assert 'audio_codec' not in result


def test_fractional_anime_special_does_not_claim_episode_two():
    """``02.5`` specials must not collapse into episode 2."""
    result = guessit(
        '[GroupName].Show.Name.-.02.5.(Special).[BD.1080p]',
        options={'show_type': 'anime'},
        cached=False,
    )

    assert result.get('episode_details') == 'Special'
    assert 'episode' not in result
    assert 'absolute_episode' not in result
