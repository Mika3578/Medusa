# coding=utf-8
"""Regression coverage for RecoverEpisodeFromEpisodeTitles (GuessIt 4.5.5)."""
from __future__ import unicode_literals

from medusa.name_parser.guessit_parser import guessit


def test_recovers_absolute_episode_parked_as_episode_title():
    """Season folders must not drop ``Title - Subtitle - 12`` episode identity."""
    release = (
        "JoJo's Bizarre Adventure (2012)/Season 02/"
        "[HorribleSubs] JoJo's Bizarre Adventure - Stardust Crusaders - 12 [1080p].mkv"
    )
    result = guessit(release, options={'show_type': 'anime'}, cached=False)

    assert result.get('title') == "JoJo's Bizarre Adventure"
    assert result.get('season') == 2
    assert result.get('episode') == 12
    assert result.get('absolute_episode') == 12
    assert result.get('alternative_title') == 'Stardust Crusaders'
    assert result.get('alias') == "JoJo's Bizarre Adventure - Stardust Crusaders"
