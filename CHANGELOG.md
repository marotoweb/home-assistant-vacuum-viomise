# Changelog

All notable changes to this integration are recorded here. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and the versions follow the release tags.

## [Unreleased] - Security and stability update

### Security

- `vacuum.send_command` now accepts only commands from an allowlist and validates parameters as a JSON list of scalar values. Unknown commands and malformed parameters are rejected with a warning.

### Added

- Configurable update interval while the vacuum is cleaning, with a default of 60 seconds.
- Extra commands field in the options, so the built-in allowlist can be extended without a code change.
- The `set_repeat` command is allowed and documented. It arms the secondary cleaning for the next task.

### Changed

- The command allowlist is always enforced.
- The device timeout is now 10 seconds.
- The README documents the Marketplace, the current attributes, and the built-in commands.

### Fixed

- Transient communication timeouts keep the previous data through two consecutive failures.
- A command that is applied without a response now triggers a refresh three seconds later.
- The README attribute values for `run_state`, `mode`, `is_mop`, `water_grade`, and `err_state`.
- The missing `vacuum_clean_point` service in the service table.

## [2026.10.21]

### Security

- Strict input validation for `vacuum.send_command`. String parameters are parsed as a JSON list of scalar values instead of being evaluated.

## [2026.4.20]

### Fixed

- Restored the legacy `vacuum.xiaomi_clean_zone` and `vacuum.xiaomi_clean_point` aliases for existing dashboards and automations.

## [2026.4.18]

### Added

- Working zone cleaning through `viomise.vacuum_clean_zone`.
- Working go-to through `viomise.vacuum_goto`.
- Map switching through `viomise.vacuum_set_map`, with `map_id`, `map_name`, or `map_index`.

## [2026.4.4]

### Added

- UI-based configuration through a config flow.
- Dedicated sensors for the main brush, side brush, filter, mop, and battery.
- Options flow for command cooldown and update interval.
- Translations for English and Portuguese.

## [2025.10.19-beta.1]

### Added

- First release of the refactored v2 structure, with the config flow, consumable sensors, and configurable options.

## Links

- [2026.10.21 release](https://github.com/marotoweb/home-assistant-vacuum-viomise/releases/tag/v2026.10.21)
- [2026.4.20 release](https://github.com/marotoweb/home-assistant-vacuum-viomise/releases/tag/v2026.4.20)
- [2026.4.18 release](https://github.com/marotoweb/home-assistant-vacuum-viomise/releases/tag/v2026.4.18)
- [2026.4.4 release](https://github.com/marotoweb/home-assistant-vacuum-viomise/releases/tag/v2026.4.4)
- [2025.10.19-beta.1 release](https://github.com/marotoweb/home-assistant-vacuum-viomise/releases/tag/v2025.10.19-beta.1)
- [All releases](https://github.com/marotoweb/home-assistant-vacuum-viomise/releases)
