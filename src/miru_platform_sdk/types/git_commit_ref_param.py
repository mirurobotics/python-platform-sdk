# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import TypedDict

__all__ = ["GitCommitRefParam"]


class GitCommitRefParam(TypedDict, total=False):
    """A reference to a git commit by `id` or `sha`. `id` wins when both are set."""

    id: str
    """ID of the git commit. Takes precedence over `sha` when both are provided."""

    sha: str
    """The SHA hash of the git commit. Used only when `id` is not provided."""
