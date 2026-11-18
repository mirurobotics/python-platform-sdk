# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import List, Optional
from typing_extensions import Literal, Required, TypedDict

from .._types import SequenceNotStr

__all__ = ["DeploymentCreateParams"]


class DeploymentCreateParams(TypedDict, total=False):
    config_instance_ids: Required[SequenceNotStr[str]]
    """
    IDs of the config instances to deploy, matching the slots of the release's
    config schemas.
    """

    description: Required[str]
    """The description of the deployment."""

    device_id: Required[str]
    """The ID of the device that the deployment is being created for."""

    release_id: Required[str]
    """The release ID which this deployment adheres to."""

    target_status: Required[Literal["staged", "deployed"]]
    """
    Desired state of the deployment: `staged`, or `deployed` if its release is the
    device's current release.
    """

    expand: List[Literal["device", "release", "parent", "config_instances", "created_by", "staged_by", "queued_by"]]
    """Fields to expand on the deployment resource."""

    parent_id: Optional[str]
    """Expected current target deployment ID; a mismatch returns 409.

    Omit to skip the check; `null` asserts none.
    """
