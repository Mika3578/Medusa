# coding=utf-8
"""Tests for the date tokens of episode naming / search patterns."""
from __future__ import unicode_literals

from datetime import date

import pytest


@pytest.fixture
def monthly_episode(create_tvshow, create_tvepisode):
    series = create_tvshow(indexerid=12, name='Show Name', lang='fr')
    return create_tvepisode(series=series, season=1, episode=5, name='Episode Name',
                            airdate=date(2016, 5, 7), release_name='', release_group='')


@pytest.mark.parametrize('pattern,expected', [
    # Uppercase tokens.
    ('%Y.%0M', '2016.05'),
    ('%MM %Y', 'Mai 2016'),
    ('%Mm.%Y', 'Mai.2016'),
    ('%0M-%YY', '05-16'),
    ('%0m-%yy', '05-16'),
    # Lowercase variants of existing tokens keep their historical meaning:
    # %y is the lowercase form of %Y (4-digit year), not a two-digit year.
    ('%s.n.%y.%0m.%0d', 'show.name.2016.05.07'),
    ('%y-%0m', '2016-05'),
])
def test_episode_date_tokens(monthly_episode, pattern, expected):
    assert monthly_episode._format_pattern(pattern) == expected
