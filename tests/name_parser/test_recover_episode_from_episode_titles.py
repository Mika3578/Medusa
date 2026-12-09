# coding=utf-8
"""Regression coverage for anime ``Title - Subtitle - 12`` under season folders."""
from __future__ import unicode_literals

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
