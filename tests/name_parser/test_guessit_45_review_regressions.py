# coding=utf-8
"""Regressions for GuessIt 4.5.5 review findings that affect Medusa parsing."""
from __future__ import unicode_literals

from medusa.name_parser.guessit_parser import guessit


def test_parent_folder_year_keeps_filename_episode():
    """A year only in the parent folder must not strip episode 12 from the file."""
    result = guessit('Show (2019)/Show - 12.mkv', cached=False)

    assert result.get('title') == 'Show'
    assert result.get('year') == 2019
    assert result.get('episode') == 12


def test_country_before_title_word_does_not_keep_opus_as_codec():
    """``US.Opus.2025`` must recover Opus as the title, not as audio_codec."""
    result = guessit('US.Opus.2025.mkv', cached=False)

    assert result.get('title') == 'Opus'
    assert result.get('year') == 2025
    assert 'audio_codec' not in result
