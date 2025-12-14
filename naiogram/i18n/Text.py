from __future__ import annotations

import warnings
from enum import Enum
from typing import Optional, TypeVar

from .I18n import I18n


K = TypeVar("K", bound=Enum)
J = TypeVar("J", bound=Enum)


class Text:
    _i18n: Optional[I18n[K, J]] = None

    @classmethod
    def set_i18n(cls, i18n: I18n[K, J]):
        cls._i18n = i18n

    def __init__(self, value: str, lang: Optional[K] = None, count: Optional[int] = None):
        """
        value: STRINGS enum qiymati yoki oddiy string
        lang: maxsus til (optional)
        count: plural uchun (optional)
        """
        self.value = value
        self.lang = lang
        self.count = count

    def resolve(self) -> str:
        if isinstance(self.value, Enum):
            if Text._i18n is None:
                # i18n o'rnatilmagan bo'lsa, enum bilan ishlash mumkin emas
                raise RuntimeError(
                    f"Text i18n object is not set, cannot resolve key '{self.value}'"
                )
            # STRINGS/PLURALS enum orqali tarjima olish
            return Text._i18n.get(self.value, lang=self.lang, count=self.count)
        
        # Oddiy string fallback
        warnings.warn(
            f"Text key '{self.value}' not found in STRINGS, using raw string",
            UserWarning
        )
        return str(self.value)

    def __str__(self):
        return self.resolve()
