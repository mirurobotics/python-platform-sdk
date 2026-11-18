# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from datetime import datetime
from typing_extensions import Literal

from .._models import BaseModel
from .principal import Principal
from .config_type import ConfigType
from .instance_slot import InstanceSlot
from .schema_document import SchemaDocument
from .schema_language import SchemaLanguage
from .config_schema_git_commit_list import ConfigSchemaGitCommitList

__all__ = ["ConfigSchema"]


class ConfigSchema(BaseModel):
    id: str
    """ID of the config schema."""

    config_type_id: str
    """ID of the config type."""

    config_type_name: str
    """The name of the config type."""

    created_at: datetime
    """Timestamp of when the config schema was created."""

    created_by_id: str
    """ID of the principal who created the config schema."""

    digest: str
    """The digest of the config schema."""

    format: Literal["json", "yaml", "cue"]

    instance_format: Literal["json", "yaml", "jsonc", "xml", "csv", "text"]
    """
    Serialization format of stored content, such as a config instance or
    calibration.
    """

    instance_slots: List[InstanceSlot]
    """Where this config schema's instances are written."""

    language: SchemaLanguage

    object: Literal["config_schema"]
    """The object type, which is always `config_schema`."""

    os: Literal["linux", "windows"]
    """An operating system family: `linux` or `windows`."""

    updated_at: datetime
    """Timestamp of when the config schema was last updated."""

    config_schema_git_commits: Optional[ConfigSchemaGitCommitList] = None
    """Git commits the config schema was registered from.

    Expand using `expand=config_schema_git_commits` in the query string.
    """

    config_type: Optional[ConfigType] = None
    """Expand the config type using `expand=config_type` in the query string."""

    created_by: Optional[Principal] = None
    """The principal who created the config schema.

    Expand using `expand=created_by` in the query string.
    """

    documents: Optional[List[SchemaDocument]] = None
    """
    Expand the config schema documents using `expand=documents` in the query string.
    """
