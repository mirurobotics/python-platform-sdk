# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import List, Optional
from typing_extensions import Literal, Required, TypedDict

from .._types import SequenceNotStr
from .git_commit_ref_param import GitCommitRefParam

__all__ = ["ReleaseCreateParams"]


class ReleaseCreateParams(TypedDict, total=False):
    config_schema_ids: Required[SequenceNotStr[str]]
    """The IDs of the config schemas included in the release."""

    version: Required[str]
    """The version of the release."""

    expand: List[Literal["config_schemas", "created_by", "archived_by"]]
    """Fields to expand on the release resource."""

    description: Optional[str]
    """A free-form description of the release."""

    git_commit_ref: GitCommitRefParam
    """A reference to a git commit by `id` or `sha`. `id` wins when both are set."""
