# coding=utf-8
"""Tests for medusa.network_timezones network lookups."""
from __future__ import unicode_literals

from medusa import network_timezones as sut

from dateutil import tz
import pytest


@pytest.fixture(autouse=True)
def missing_networks(monkeypatch):
    missing = set()
    monkeypatch.setattr(sut, 'missing_network_timezones', missing)
    return missing


@pytest.mark.parametrize('network', ['PLANÈTE+', 'Planète+'])
def test_local_timezone_fills_remote_gap(network, missing_networks):
    result = sut.get_network_timezone(network, {})

    assert tz.gettz('Europe/Paris') == result
    assert set() == missing_networks


def test_remote_timezone_wins_over_local():
    result = sut.get_network_timezone('PLANÈTE+', {'PLANÈTE+': 'America/New_York'})

    assert tz.gettz('America/New_York') == result


def test_unknown_network_falls_back_to_app_timezone(missing_networks):
    result = sut.get_network_timezone('Planete+', {})

    assert sut.app_timezone == result
    assert {'Planete+'} == missing_networks
