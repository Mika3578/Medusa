#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""Guessit customization."""
from __future__ import unicode_literals

from guessit import api as guessit_api
from guessit.api import default_api
from guessit.rules import rebulk_builder as upstream_rebulk_builder

from medusa.name_parser.rules.expected_patch import apply_expected_value_patch
from medusa.name_parser.rules.properties import (
    blacklist,
    container,
    other,
    screen_size,
    source
)
from medusa.name_parser.rules.rules import rules

# Must run before configure() rebuilds title/release_group expected matchers.
apply_expected_value_patch()


def rebulk_builder(config):
    """Build GuessIt rules and always re-attach Medusa customizations.

    GuessIt 4.5.5 rebuilds ``rebulk`` when ``advanced_config`` changes. Appending
    Medusa rules only once after ``configure()`` loses them on the next rebuild.
    """
    rebulk = upstream_rebulk_builder(config)
    rebulk.rebulk(blacklist())
    rebulk.rebulk(source())
    rebulk.rebulk(screen_size())
    rebulk.rebulk(other())
    rebulk.rebulk(container())
    rebulk.rebulk(rules())
    return rebulk


# Default configure/guessit path imports ``rebulk_builder`` from ``guessit.api``.
guessit_api.rebulk_builder = rebulk_builder
default_api.configure({}, force=True)
