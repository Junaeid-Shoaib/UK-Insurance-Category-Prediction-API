from pydantic import BaseModel, Field, computed_field, PrivateAttr
from typing import Literal, Annotated
import numpy as np

from config.city_imd_probs import city_imd_probs

_rng = np.random.default_rng(42)

# ---------- Pydantic request model ----------
class Userinput(BaseModel):
    age: Annotated[int, Field(..., ge=18, le=90, description="Age in years (18 to 90)")]
    weight: Annotated[float, Field(..., gt=30, lt=300, description="Weight in kg")]
    height: Annotated[float, Field(..., gt=1.2, lt=2.3, description="Height in metres")]
    income_gbp: Annotated[float, Field(..., ge=0, le=1_000_000, description="Annual income in GBP")]
    smoker: Annotated[bool, Field(..., description="True if current smoker")]
    city: Annotated[str, Field(..., min_length=2, max_length=64, description="UK city")]
    occupation: Annotated[
        Literal[
            "office","manual","public_safety","driver","freelancer",
            "unemployed","retired","government_job","private_job","business_owner"
        ],
        Field(..., description="Occupation category")
    ]
     
    _imd_cache: int | None = PrivateAttr(default=None)

    @computed_field
    @property
    def bmi(self) -> float:
        return round(self.weight / (self.height ** 2), 2)

    @computed_field
    @property
    def age_group(self) -> Literal["young_adult","middle_aged","pre_senior","senior"]:
        if self.age < 35:  return "young_adult"
        if self.age < 50:  return "middle_aged"
        if self.age < 65:  return "pre_senior"
        return "senior"

    @computed_field
    @property
    def lifestyle_risk(self) -> Literal["very_high","high","medium","low"]:
        if self.smoker and self.bmi >= 30: return "very_high"
        if self.smoker: return "high"
        if (not self.smoker) and self.bmi >= 30: return "medium"
        return "low"

    @computed_field
    @property
    def imd_decile(self) -> int:
        # sample ONCE per instance
        if self._imd_cache is None:
            probs = city_imd_probs.get(self.city, [0.10]*10)
            self._imd_cache = int(_rng.choice(np.arange(1, 11), p=np.array(probs)))
        return self._imd_cache

    @computed_field
    @property
    def deprivation_tier(self) -> Literal["high_deprivation","mid_deprivation","low_deprivation"]:
        d = self.imd_decile
        if d <= 3:  return "high_deprivation"
        if d <= 7:  return "mid_deprivation"
        return "low_deprivation"