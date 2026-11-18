# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing_extensions import Literal

from .._models import BaseModel

__all__ = ["InstanceContent"]


class InstanceContent(BaseModel):
    data: str
    """The content's values, serialized in `format`."""

    format: Literal["json", "yaml", "jsonc", "xml", "csv", "text"]
    """
    Serialization format of stored content, such as a config instance or
    calibration.
    """
