# custom_components/viomise/command_params.py
"""Helpers for validating parameters sent to the Viomi SE vacuum."""
from __future__ import annotations

import json
from typing import Any

# Types accepted as individual command parameters.
_SCALAR_TYPES = (str, int, float, bool, type(None))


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
