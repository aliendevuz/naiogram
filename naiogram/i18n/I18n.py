from __future__ import annotations

from typing import TypeVar, Generic
from enum import Enum

from .PluralCategory import PluralCategory


K = TypeVar("K", bound=Enum)
J = TypeVar("J", bound=Enum)


class I18n(Generic[K, J]):
    def __init__(
            self,
            translations: dict[K, dict[J, str | dict[str, str]]]
        ):
        languages = translations.keys()
        if not languages:
            raise ValueError("languages must be a non-empty list")
        self._translations = translations
        self._languages = languages
        self._default_language = languages[0]

    def get(self, key: J, lang: K | None = None, count: int | None = None) -> str:
        if lang is None:
            lang = self._default_language

        strings = self._translations.get(lang)
        if strings is None:
            raise KeyError(f"Language '{lang}' not found")

        value = strings.get(key)
        if value is None:
            raise KeyError(f"{key} not found for lang {lang}")

        if count is None:
            if not isinstance(value, str):
                raise ValueError(f"Count required for {key.name}")
            return value

        if not isinstance(value, dict):
            raise ValueError(f"{key.name} does not support plural")

        # TODO: Later, we add other option for plurals
        plural = PluralCategory.ONE if count == 1 else PluralCategory.OTHER
        # use the enum's value as dict key (strings like "one"/"other")
        plural_key = plural.value
        plural_str = value.get(plural_key) or value.get(PluralCategory.OTHER.value)
        if plural_str is None:
            raise KeyError(f"Plural form '{plural_key}' not found for {key.name} in lang {lang}")

        return plural_str.format(count=count)
