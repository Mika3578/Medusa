# coding=utf-8
"""GuessIt 4.5.5 must keep Medusa rules across configure rebuilds."""
from __future__ import unicode_literals

from medusa.name_parser.guessit_parser import guessit
from medusa.name_parser.rules import default_api


def _has_medusa_rule(rule_name):
    names = [
        type(rule).__name__
        for rule in default_api.rebulk.effective_rules({'type': 'episode'})
    ]
    return rule_name in names


def test_season_dash_episode_survives_prior_parse():
    """A first parse must not drop SeasonDashEpisodeNumbers on rebuild."""
    # Prime configure/cache with a different option set.
    guessit('Show.Name.S01E01.mkv', cached=False)

    assert _has_medusa_rule('SeasonDashEpisodeNumbers')

    result = guessit('Show Name - S11-01 - Episode Title (Group).mkv', cached=False)
    assert result.get('season') == 11
    assert result.get('episode') == 1
    assert result.get('episode_title') == 'Episode Title'
