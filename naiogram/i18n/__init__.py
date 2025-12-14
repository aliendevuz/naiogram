

__all__ = ["PluralCategory", "Text", "I18n"]

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .PluralCategory import PluralCategory
    from .Text import Text
    from .I18n import I18n

def __getattr__(name: str):
    if name == "PluralCategory":
        from .PluralCategory import PluralCategory as _v
        return _v
    if name == "Text":
        from .Text import Text as _v
        return _v
    if name == "I18n":
        from .I18n import I18n as _v
        return _v
    raise AttributeError(name)

def __dir__():
    return __all__
