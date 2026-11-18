# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import List, Optional
from datetime import datetime
from typing_extensions import Literal

from .release import Release
from .._models import BaseModel
from .principal import Principal
from .config_instance import ConfigInstance

__all__ = ["Deployment"]


class Deployment(BaseModel):
    id: str
    """ID of the deployment."""

    activity_status: Literal["drifted", "staged", "queued", "deployed", "removing", "archived"]
    """
    Last known activity state of the deployment: `drifted`, `staged`, `queued`,
    `deployed`, `removing` or `archived`.
    """

    archived_at: Optional[datetime] = None
    """Timestamp of when the agent last confirmed the deployment was archived.

    Not cleared on later transitions.
    """

    created_at: datetime
    """Timestamp of when the deployment was created."""

    created_by_id: str
    """ID of the principal who created the deployment."""

    deployed_at: Optional[datetime] = None
    """Timestamp of when the agent last confirmed the deployment was deployed.

    Not cleared on later transitions.
    """

    description: str
    """The description of the deployment."""

    device_id: str
    """ID of the device."""

    error_status: Literal["none", "failed", "retrying"]
    """
    Last known error state of the deployment: `none`, `retrying` while the agent
    retries, or `failed`.
    """

    object: Literal["deployment"]
    """The object type, which is always `deployment`."""

    parent_id: Optional[str] = None
    """ID of the deployment that this deployment was patched from."""

    queued_at: Optional[datetime] = None
    """
    Timestamp of when a principal last queued the deployment to be deployed to its
    device.
    """

    queued_by_id: Optional[str] = None
    """ID of the principal who queued the deployment."""

    release_id: str
    """ID of the release."""

    staged_at: Optional[datetime] = None
    """Timestamp of when the deployment was staged."""

    staged_by_id: Optional[str] = None
    """ID of the principal who staged the deployment."""

    status: Literal["drifted", "staged", "queued", "deployed", "removing", "archived", "failed", "retrying"]
    """
    Combined deployment status: the error status when there is an error, otherwise
    the activity status.
    """

    target_status: Literal["staged", "deployed", "archived"]
    """Desired state of the deployment: `staged`, `deployed` or `archived`."""

    updated_at: datetime
    """Timestamp of when the deployment was last updated."""

    config_instances: Optional[List[ConfigInstance]] = None
    """
    Expand the config instances using `expand=config_instances` in the query string.
    """

    created_by: Optional[Principal] = None
    """The principal who created the deployment.

    Expand using `expand=created_by` in the query string.
    """

    device: Optional["Device"] = None
    """Expand the device using `expand=device` in the query string."""

    parent: Optional["Deployment"] = None
    """The deployment this one was patched from.

    Expand using `expand=parent` in the query string.
    """

    queued_by: Optional[Principal] = None
    """The principal who queued the deployment.

    Expand using `expand=queued_by` in the query string.
    """

    release: Optional[Release] = None
    """Expand the release using `expand=release` in the query string."""

    staged_by: Optional[Principal] = None
    """The principal who staged the deployment.

    Expand using `expand=staged_by` in the query string.
    """


from .device import Device
