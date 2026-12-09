## lib
Folder | Package | Version / Commit | Used By | Notes / Modules
:----: | :-----: | :--------------: | :------ | :--------------
lib | **`native`** | - | `pymediainfo` | **Not a package**
lib | **`pytvmaze`** | [2.0.7](https://pypi.org/project/pytvmaze/2.0.7/) | **`medusa`** | **Modified**: [#1706](https://github.com/pymedusa/Medusa/pull/1706)
lib | `rtorrent-python` | [0.2.9](https://pypi.org/project/rtorrent-python/0.2.9/) | **`medusa`** | Module: `rtorrent`<br>**Modified**: [commit log](https://github.com/pymedusa/Medusa/commits/master/lib/rtorrent)
lib | **`send2trash`** | [1.5.0](https://pypi.org/project/Send2Trash/1.5.0/) | **`medusa`** | **Modified**: Applied [hsoft/send2trash#33](https://github.com/hsoft/send2trash/pull/33)
lib | **`shutil_custom`** | - | **`medusa`** | **Custom**
lib | **`simpleanidb`** | pymedusa/[5d26c8c](https://github.com/pymedusa/simpleanidb/tree/5d26c8c146891225c05651821ef34ced0c118221) | **`medusa`** | -
lib | **`traktor`** | - | **`medusa`** | **Custom**
lib | **`imdbpie`** | 5.6.5 | **`medusa`** | **Custom**
lib | **`boto`** | 2.48.0 | **`imdbpie`** | **Custom**
lib | **`knowit`** | 0.5.11 | **`medusa`** | **Custom**
lib | **`trakit`** | 0.2.5 | **`knowit`** | **Custom**
lib | **`guessit`** | 4.5.5 | **`medusa`** | Vendored from PyPI GuessIt 4.5.5 wheel.<br>**Stock vs Medusa deltas:**<br>- `rules/common/expected.py`: **stock** (do not edit on renewals).<br>- `monkeypatch.py`: stock GuessIt 4.5.5 Match.advanced + Match.value list-copy guard ([guessit#822](https://github.com/guessit-io/guessit/issues/822)); Medusa only preserves a renewal docstring header.<br>- `api.py`: Medusa follow-up — build `advanced_config`/`rebulk` into locals before commit so a failed `rules_builder` cannot cache a mismatched rule set (candidate upstream).<br>- `rules/properties/episodes.py`: Medusa follow-up — `RemoveWeakIfMovie` removes weak episodes only inside the year-bearing filepart so a parent-folder year cannot strip `Show (2019)/Show - 12.mkv` (candidate upstream).<br>- `rules/properties/title.py`: Medusa follow-up — title-word reclaim after country/language; glued exception limited to `audio_channels` after `audio_codec` (candidate upstream).<br>- `schema_builder.py`: Medusa follow-up — boolean / non-integer numeric enum type inference (candidate upstream; unused by Medusa runtime).<br>- `medusa/name_parser/rules/expected_patch.py`: `expected_title` / `expected_group` keep original punctuation (GuessIt 3.x value semantics). Applied before `default_api.configure`.<br>- `medusa/name_parser/rules/__init__.py`: inject Medusa `rebulk_builder` for `default_api` only so GuessIt 4.5.5 config rebuilds keep Medusa rules without affecting other `GuessItApi` instances.
lib | **`future`** | 1.0.0 | **`medusa`** | **Custom**
