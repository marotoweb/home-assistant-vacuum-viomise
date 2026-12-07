# custom_components/viomise/command_params.py
"""Helpers for validating commands sent to the Viomi SE vacuum."""
from __future__ import annotations

import json
import re
from typing import Any

# Types accepted as individual command parameters.
_SCALAR_TYPES = (str, int, float, bool, type(None))

# Commands the integration sends itself, plus the ones documented for dashboard
# cards and advanced configurations.
BASE_ALLOWED_COMMANDS: frozenset[str] = frozenset({
    "set_uploadmap",
    "set_zone",
    "set_mode",
    "set_mode_withroom",
    "set_pointclean",
    "set_charge",
    "set_resetpos",
    "set_suction",
    "set_mop",
    "set_moproute",
    "set_repeat",
    "get_map",
    "set_map",
    "get_properties",
    "miIO.info",
})

# A command name is a simple identifier, optionally with a dot (miIO.info).
_COMMAND_NAME_RE = re.compile(r"^[A-Za-z_][A-Za-z0-9_.]*$")
MAX_EXTRA_COMMANDS = 50
MAX_COMMAND_LENGTH = 64


def normalize_send_command_params(params: Any) -> list[Any] | None:
    """Normalize and validate parameters for a raw vacuum command.

    Accepts ``None``, a list of scalar values, a single string containing a
    JSON list of scalars, or a single numeric string (legacy compatibility).

    Raises:
        ValueError: if ``params`` has an unsupported type or contains a
            non-scalar element.
    """
    if params is None:
        return None

    # Be tolerant if a caller passes a bare string.
    if isinstance(params, str):
        params = [params]

    if not isinstance(params, list):
        raise ValueError(f"unsupported params type: {type(params).__name__}")

    # Legacy compatibility: a single string may encode a JSON list or an int.
    if len(params) == 1 and isinstance(params[0], str):
        raw = params[0].strip()
        if raw.startswith("[") and raw.endswith("]"):
            try:
                parsed = json.loads(raw)
            except json.JSONDecodeError as exc:
                raise ValueError(f"invalid JSON list: {exc}") from exc
            if not isinstance(parsed, list):
                raise ValueError("JSON value is not a list")
            params = parsed
        elif raw.isnumeric():
            params = [int(raw)]

    # Every element must be a scalar, regardless of list length.
    for item in params:
        if not isinstance(item, _SCALAR_TYPES):
            raise ValueError(f"non-scalar element: {type(item).__name__}")

    return params


def parse_extra_commands(raw: str | None) -> list[str]:
    """Split a comma, newline or space separated string into unique names.

    The result is not validated. Use :func:`validate_extra_commands` for input
    that comes from the options form.
    """
    if not raw:
        return []

    commands: list[str] = []
    for part in re.split(r"[,\n\r]+", raw):
        part = part.strip()
        if part and part not in commands:
            commands.append(part)
    return commands


def validate_extra_commands(raw: str | None) -> list[str]:
    """Validate user-provided command names and return them as a list.

    Raises:
        ValueError: if a name is malformed, too long, or the list has too many
            entries.
    """
    commands = parse_extra_commands(raw)

    if len(commands) > MAX_EXTRA_COMMANDS:
        raise ValueError(f"at most {MAX_EXTRA_COMMANDS} commands are allowed")

    for command in commands:
        if len(command) > MAX_COMMAND_LENGTH:
            raise ValueError(f"command name is too long: {command[:20]}...")
        if not _COMMAND_NAME_RE.match(command):
            raise ValueError(f"invalid command name: {command}")

    return commands


def is_command_allowed(command: str, extra_commands: str | None) -> bool:
    """Return True when the command may be sent through the service."""
    if command in BASE_ALLOWED_COMMANDS:
        return True
    return command in parse_extra_commands(extra_commands)
