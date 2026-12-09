# coding=utf-8
"""GuessIt 4.5.5 must keep Medusa rules across configure rebuilds."""
from __future__ import unicode_literals

from guessit.api import GuessItApi

from medusa.name_parser.guessit_parser import guessit
from medusa.name_parser.rules import default_api, rebulk_builder


def _rule_names(api, options=None):
    return [
        type(rule).__name__
        for rule in api.rebulk.effective_rules(options or {'type': 'episode'})
    ]


def _medusa_rule_count(api, options=None):
    return _rule_names(api, options).count('SeasonDashEpisodeNumbers')


def test_season_dash_episode_survives_prior_parse():
    """A first parse must not drop SeasonDashEpisodeNumbers on rebuild."""
    guessit('Show.Name.S01E01.mkv', cached=False)

    assert 'SeasonDashEpisodeNumbers' in _rule_names(default_api)

    result = guessit('Show Name - S11-01 - Episode Title (Group).mkv', cached=False)
    assert result.get('season') == 11
    assert result.get('episode') == 1
    assert result.get('episode_title') == 'Episode Title'


def test_advanced_config_rebuild_keeps_medusa_rules_once():
    """Changing advanced_config rebuilds rebulk but keeps Medusa rules exactly once."""
    default_api.configure({'type': 'episode'}, force=True)
    assert _medusa_rule_count(default_api) == 1

    broken = {
        'type': 'episode',
        'advanced_config': {
            'streaming_service': {
                'Probe': {'regex': 'PROBE'},
            },
        },
    }
    default_api.configure(broken, force=True)
    assert _medusa_rule_count(default_api) == 1

    default_api.configure({'type': 'episode', 'show_type': 'anime'}, force=True)
    assert _medusa_rule_count(default_api) == 1

    result = guessit('Show Name - S11-01 - Episode Title (Group).mkv', cached=False)
    assert result.get('episode') == 1


def test_repeated_parses_do_not_rebuild_rules(monkeypatch):
    """Same options must reuse the built rebulk instead of rebuilding on every parse."""
    import medusa.name_parser.rules as medusa_rules

    builds = []
    real_builder = medusa_rules.rebulk_builder

    def counting_builder(config):
        builds.append(config)
        return real_builder(config)

    monkeypatch.setattr(medusa_rules, 'rebulk_builder', counting_builder)
    default_api.configure({'type': 'episode'}, force=True)
    guessit('Show.Name.S01E01.mkv', cached=False)
    builds.clear()

    for number in range(2, 6):
        guessit('Show.Name.S01E{0:02d}.mkv'.format(number), cached=False)

    assert builds == []


def test_fresh_guessit_api_stays_stock():
    """Other GuessItApi instances must not inherit Medusa's builder."""
    stock = GuessItApi()
    stock.configure({'type': 'episode'}, force=True)
    assert 'SeasonDashEpisodeNumbers' not in _rule_names(stock)
    assert 'RemoveProductionYearAsSeason' not in _rule_names(stock)
    assert callable(rebulk_builder)
