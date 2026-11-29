from pydantic import BaseModel
from typing import Literal
from canon_ccapi.models.shooting import ShootingSettings, StringValue
from canon_ccapi.models.devicestatus import BatteryList, CurrentDirectory, StorageList, Battery, Lens, Temperatur, Temperature
from canon_ccapi.models.common import StringName, StringStartStop, StringValueAbility, StringOnOff
from canon_ccapi.models.functions import DateTime
from canon_ccapi.models.registeredname import Copyright, Author


class PollingStatus(ShootingSettings):
   storage: StorageList | None = None
   currentstorage: CurrentDirectory | None = None
   currentdirectory: CurrentDirectory | None = None
   battery: Battery | None = None
   batteryList: BatteryList | None = None
   lens: Lens | None = None
   temperature: Temperature | None = None
   copyright: Copyright | None = None
   author: Author | None = None
   datetime: DateTime | None = None
   beep: StringValueAbility | None = None
   displayoff: StringValueAbility | None = None
   autopoweroff: StringValueAbility | None = None
   cardformat: StringName | None = None
   recordfunctions_separate: StringValueAbility | None = None
   recordfunctions_stillimage: StringValueAbility | None = None
   recordfunctions_movie: StringValueAbility | None = None
   cardselection_stillimage: StringValueAbility | None = None
   cardselection_movie: StringValueAbility | None = None
   moviemode: StringOnOff | None = None
   recbutton: StringStartStop | None = None
   zoom: StringValueAbility | None = None


   movieformat
   recordable
   liveview
   effective_value_av
   effective_value_tv
   effective_value_iso
   effective_value_exposure
   addedcontents
   updatedcontents

