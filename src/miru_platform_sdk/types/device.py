# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from datetime import datetime
from typing_extensions import Literal

from .release import Release
from .._models import BaseModel
from .principal import Principal

__all__ = ["Device"]


class Device(BaseModel):
    id: str
    """ID of the device."""

    agent_version: Optional[str] = None
    """The version of the agent the device is running."""

    arch: Optional[Literal["x86_64", "aarch64"]] = None
    """A CPU architecture: `x86_64` or `aarch64`."""

    archived_at: Optional[datetime] = None
    """Timestamp of when the device was archived."""

    archived_by_id: Optional[str] = None
    """ID of the principal who archived the device."""

    created_at: datetime
    """Timestamp of when the device was created."""

    created_by_id: str
    """ID of the principal who created the device."""

    description: Optional[str] = None
    """A free-form description of the device."""

    group_id: Optional[str] = None
    """ID of the group this device belongs to."""

    hostname: Optional[str] = None
    """The hostname of the device as reported by the agent."""

    kernel_version: Optional[str] = None
    """The operating system kernel version string reported by the agent."""

    last_connected_at: Optional[datetime] = None
    """
    Timestamp of when the device last made an initial connection, not when it was
    last seen.
    """

    last_disconnected_at: Optional[datetime] = None
    """
    Timestamp of when the device was last disconnected (this is not the same as the
    last time the device was seen).
    """

    name: str
    """Name of the device."""

    object: Literal["device"]
    """The object type, which is always `device`."""

    os: Optional[Literal["linux", "windows"]] = None
    """An operating system family: `linux` or `windows`."""

    os_version: Optional[str] = None
    """
    Human-readable OS version reported by the agent, such as `Ubuntu 22.04` or
    `Windows 11 Pro`.
    """

    status: Literal["inactive", "activating", "online", "offline", "archived"]
    """Status of the device.

    A device is `online` if its agent pinged Miru in the last 60 seconds.
    """

    updated_at: datetime
    """Timestamp of when the device was last updated."""

    archived_by: Optional[Principal] = None
    """The principal who archived the device.

    Expand using `expand=archived_by` in the query string.
    """

    created_by: Optional[Principal] = None
    """The principal who created the device.

    Expand using `expand=created_by` in the query string.
    """

    current_deployment: Optional["Deployment"] = None
    """The current deployment for the device."""

    current_release: Optional[Release] = None
    """The current release for the device."""

    group: Optional["Group"] = None
    """The group this device belongs to."""


from .group import Group
from .deployment import Deployment
