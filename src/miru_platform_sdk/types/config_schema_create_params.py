# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import List, Iterable
from typing_extensions import Literal, Required, TypedDict

from .._types import SequenceNotStr
from .schema_language import SchemaLanguage
from .instance_slot_param import InstanceSlotParam
from .git_commit_ref_param import GitCommitRefParam

__all__ = ["ConfigSchemaCreateParams", "ConfigTypeRef", "Document", "GitCommit"]


class ConfigSchemaCreateParams(TypedDict, total=False):
    config_type_ref: Required[ConfigTypeRef]
    """A reference to a config type by `id` or `slug`. `id` wins when both are set."""

    documents: Required[Iterable[Document]]
    """The schema document files."""

    format: Required[Literal["json", "yaml", "cue"]]

    language: Required[SchemaLanguage]

    expand: List[Literal["documents", "config_type", "config_schema_git_commits", "created_by"]]
    """Fields to expand on the config schema resource."""

    git_commit: GitCommit
    """The git commit to link to this config schema."""

    instance_format: Literal["json", "yaml", "jsonc", "xml", "csv", "text"]
    """
    Serialization format of stored content, such as a config instance or
    calibration.
    """

    instance_slots: Iterable[InstanceSlotParam]
    """Where this config schema's instances are written."""


class ConfigTypeRef(TypedDict, total=False):
    """A reference to a config type by `id` or `slug`. `id` wins when both are set."""

    id: str
    """ID of the config type. Takes precedence over `slug` when both are provided."""

    slug: str
    """An immutable, code-friendly name for the config type.

    Used only when `id` is not provided.
    """


class Document(TypedDict, total=False):
    data: Required[str]
    """The raw document content."""

    name: Required[str]
    """The name of this document."""


class GitCommit(TypedDict, total=False):
    """The git commit to link to this config schema."""

    commit_ref: Required[GitCommitRefParam]
    """A reference to a git commit by `id` or `sha`. `id` wins when both are set."""

    schema_filepaths: Required[SequenceNotStr[str]]
    """Paths of the config schema files, relative to the git repository root.

    JSON Schema takes one file; CUE can take several.
    """
