from pydantic import BaseModel, Field, model_validator
from typing import Literal

LiveViewSize = Literal["off", "small", "medium"]
CameraDisplay = Literal["on", "off", "keep"]
LiveViewDataKind = Literal["image", "info", "both"]

class LiveView(BaseModel):
    liveviewsize: LiveViewSize #Live view size
    cameradisplay: CameraDisplay #Camera display setting

class RTPRequest(BaseModel):
    action: Literal["start", "stop"]
    ipaddress: IPvAnyAddress

class AFFrame(BaseModel):
    select: Literal[0, 1, 2]
    x: int
    y: int
    width: int
    height: int


class VisibleRegion(BaseModel):
    x: int
    y: int
    width: int
    height: int


class AFFrameInformation(BaseModel):
    afframenum: int
    afframe: dict[str, AFFrame]
    visible: VisibleRegion


class AFArea(BaseModel):
    afareanum: int
    afarea: dict[str, AFFrame]


class AFAreaInformation(BaseModel):
    auto: AFArea
    large_zone: AFArea
    zone: AFArea
    visible: VisibleRegion


