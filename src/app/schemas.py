"""this validates the incoming user data 
ensures machine sensor data sent by the user is having the 
correct datatype and valid values"""

from typing import Literal
from pydantic import BaseModel, Field

class Reading(BaseModel):
    type :Literal["L", "M", "H"]
    air_temp: float = Field(gt=0)
    process_temp: float = Field(gt=0)
    speed: float = Field(gt=0)
    torque: float = Field(ge=0)
    tool_wear: float = Field(ge=0)