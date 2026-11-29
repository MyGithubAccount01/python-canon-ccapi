from pydantic import BaseModel, model_validator
from canon_ccapi.models.common import StringValue, RangeAbility, StringValueAbility
from typing import Literal

    
class ShootingSettings(BaseModel):
    shootingmode: StringValue | None = None
    shootingmodedial: StringValue | None = None
    shootingmodedial_movie: StringValue | None = None

    av: StringValueAbility | None = None
    tv: StringValueAbility | None = None
    iso: StringValueAbility | None = None
    exposure: StringValueAbility | None = None
    wb: StringValueAbility | None = None
    colortemperature: RangeAbility | None = None

    afoperation: StringValue | None = None
    afmethod: StringValueAbility | None = None

    stillimagequality: StillImageQuality | None = None
    stillimageaspectratio: StringValueAbility | None = None

    flash: StringValueAbility | None = None
    metering: StringValueAbility | None = None
    drive: StringValueAbility | None = None
    aeb: StringValueAbility | None = None
    wbshift: WBShift | None = None
    wbbracket: StringValueAbility | None = None

    colorspace: StringValueAbility | None = None
    picturestyle: StringValueAbility | None = None
    picturestyle_auto: PictureStyle | None = None
    picturestyle_standard: PictureStyle | None = None
    picturestyle_portrait: PictureStyle | None = None
    picturestyle_landscape: PictureStyle | None = None
    picturestyle_finedetail: PictureStyle | None = None
    picturestyle_neutral: PictureStyle | None = None
    picturestyle_faithful: PictureStyle | None = None
    picturestyle_monochrome: PictureStyle | None = None
    picturestyle_userdef1: PictureStyle | None = None
    picturestyle_userdef1_basicpicturestyle: PictureStyle | None = None
    picturestyle_userdef2: PictureStyle | None = None    
    picturestyle_userdef2_basicpicturestyle: PictureStyle | None = None
    picturestyle_userdef3: PictureStyle | None = None
    picturestyle_userdef3_basicpicturestyle: PictureStyle | None = None
    moviequality: StringValueAbility | None = None
    soundrecording: StringValueAbility | None = None
    soundrecording_level: RangeAbility | None = None
    soundrecording_windfilter: StringValueAbility | None = None
    soundrecording_attenuator: StringValueAbility | None = None

    #ver110
    trackingsetting: StringValueAbility | None = None
    shuttermode: StringValueAbility | None = None
    stillimagequality = StringValueAbility | None = None
    stillimagecompression_large: StringValueAbility | None = None
    stillimagecompression_medium: StringValueAbility | None = None
    stillimagecompression_medium1: StringValueAbility | None = None
    stillimagecompression_medium2: StringValueAbility | None = None
    stillimagecompression_small: StringValueAbility | None = None
    stillimagecompression_small1: StringValueAbility | None = None
    stillimagecompression_small2: StringValueAbility | None = None
    hdr: StringValueAbility | None = None
    antiflickershoot: StringValueAbility | None = None
    hfantiflickershoot: StringValueAbility | None = None
    hfflickertv: StringValue | None = None
    highframerate: StringValueAbility | None = None
    moviecropping: StringValueAbility | None = None

RawQuality = Literal["none", "raw", "craw"]

JpegQuality = Literal[
    "none",
    "large_fine",
    "large_normal",
    "medium_fine",
    "medium_normal",
    "small",
]

class StillImageQualityValue(BaseModel):
    raw: RawQuality
    jpeg: JpegQuality

class StillImageQualityAbility(BaseModel):
    raw: list[RawQuality]
    jpeg: list[JpegQuality]

class StillImageQuality(BaseModel):
    value: StillImageQualityValue
    ability: StillImageQualityAbility

    @model_validator(mode="after")
    def validate_ability(self):
        if self.value.raw not in self.ability.raw:
            raise ValueError("raw value must be one of the advertised abilities")

        if self.value.jpeg not in self.ability.jpeg:
            raise ValueError("jpeg value must be one of the advertised abilities")

        return self

class WBShiftValue(BaseModel):
    ba: int
    mg: int

class WBShiftAbility(BaseModel):
    ba: RangeAbility
    mg: RangeAbility

class WBShift(BaseModel):
    value: WBShiftValue
    ability: WBShiftAbility

    @model_validator(mode="after")
    def validate_values(self):
        for name in ("ba", "mg"):
            current = getattr(self.value, name)
            ability = getattr(self.ability, name)

            if not ability.min <= current <= ability.max:
                raise ValueError(f"{name} value is outside the supported range")

            if ability.step <= 0 or (current - ability.min) % ability.step != 0:
                raise ValueError(f"{name} value does not match the supported step")

        return self

class PictureStyleValue(BaseModel):
    sharpness_strength: int
    sharpness_fineness: int
    sharpness_threshold: int
    contrast: int
    saturation: int
    colortone: int

class PictureStyleAbility(BaseModel):
    sharpness_strength: RangeAbility
    sharpness_fineness: RangeAbility
    sharpness_threshold: RangeAbility
    contrast: RangeAbility
    saturation: RangeAbility
    colortone: RangeAbility

class PictureStyle(BaseModel):
    value: PictureStyleValue
    ability: PictureStyleAbility

    @model_validator(mode="after")
    def validate_values(self):
        for name in PictureStyleValue.model_fields:
            current = getattr(self.value, name)
            ability = getattr(self.ability, name)

            if not ability.min <= current <= ability.max:
                raise ValueError(f"{name} is outside the supported range")

            if ability.step <= 0 or (current - ability.min) % ability.step != 0:
                raise ValueError(f"{name} does not match the supported step")

        return self

# TODO: Move this info to classes/client implementation
Sample = Literal["5472x2886_5994_raw_standard", #5472x2886 59.94fps RAW",
                 "4096x2160_5994_alli_standard_crop", #4096x2160 59.94fps For editing (ALL-I) Movie crop",
                 "1920x1080_2997_ipb_standard", #1920x1080 29.97fps Standard (IPB)",
                 "1920x1080_2500_ipb_light"] #1920x1080 25.00fps Light (IPB)"
ImageSize = Literal["4k", #3840x2160 (models with Digic8)
                   "fhd", #1920x1080 (models with Digic8)
                   "hd", #1280x720 (models with Digic8)
                   "8192x4320", #8192x4320
                   "7680x4320", #7680x4320
                   "6000x3164", #6000x3164
                   "5472x2886", #5472x2886
                   "4096x2160", #4096x2160
                   "3840x2160", #3840x2160
                   "1920x1080", #1920x1080
                   "rawsize", #RAW
                   "fullsize", #Fullsize (OpenGate ON)
                   "rawfullsize" #RAW + Fullsize
                  ]

FrameRate = Literal["17982", #179.82fps
    "15000", #150.00fps
    "11988", #119.9fps
    "10000", #100.0fps
    "5994", #59.94fps
    "5000", #50.00fps
    "2997", #29.97fps
    "2500", #25.00fps
    "2400", #24.00fps
    "2398" #23.98fps
    ]

Compression = Literal["raw", #RAW
    "alli", #ALL-I
    "ipb", #IPB
    "longgop", #Long GOP
    "intra" #Intra-frame
]

MovieMode = Literal[
    "crop", #Movie cropping
    "fine" #Fine Movie
]
#########

class PowerZoomValue(BaseModel):
    speed: Literal["slow", "fast"]
    level: int

class PowerZoomAbility(BaseModel):
    speed: list[Literal["slow", "fast"]]
    level: RangeAbility

class PowerZoom(BaseModel):
    value: PowerZoomValue
    ability: PowerZoomAbility

    @model_validator(mode="after")
    def validate_values(self):
        if self.value.speed not in self.ability.speed:
            raise ValueError("Unsupported zoom speed")

        minimum = self.ability.level.min
        maximum = self.ability.level.max
        step = self.ability.level.step

        if not minimum <= self.value.level <= maximum:
            raise ValueError("Zoom level outside supported range")

        if step <= 0 or (self.value.level - minimum) % step != 0:
            raise ValueError("Zoom level does not match supported step")

        return self
