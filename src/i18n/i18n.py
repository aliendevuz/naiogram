from enum import Enum
from naiogram.i18n.I18n import I18n
from .lang import en
from .lang import uz


class Language(str, Enum):
    EN = "en"
    UZ = "uz"


i18n = I18n(
    languages=[
        Language.EN,
        Language.UZ
    ],
    translations={
        Language.EN: en,
        Language.UZ: uz
    }
)
