# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal, Required, TypedDict

__all__ = ["InstanceContentParam"]


class InstanceContentParam(TypedDict, total=False):
    data: Required[str]
    """The content's values, serialized in `format`."""

    format: Required[Literal["json", "yaml", "jsonc", "xml", "csv", "text"]]
    """
    Serialization format of stored content, such as a config instance or
    calibration.
    """
