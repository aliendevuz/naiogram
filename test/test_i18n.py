from enum import Enum
import os
import sys
import pytest

# ensure project root is on sys.path so `src` and `naiogram` packages can be imported by pytest
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from naiogram.i18n.Text import Text
from naiogram.i18n.I18n import I18n
from naiogram.i18n.PluralCategory import PluralCategory

# import real app examples
from src.i18n.i18n import Language, i18n as app_i18n
from src.i18n.keys import STRINGS, PLURALS


@pytest.fixture(autouse=True)
def reset_i18n():
	# ensure Text._i18n is reset between tests
	Text.set_i18n(None)
	yield
	Text.set_i18n(None)


def make_i18n(translations=None):
	# fallback helper to build a minimal custom I18n if needed
	if translations is None:
		translations = {
			Language.EN: {
				STRINGS.HELLO: "Hello!",
				PLURALS.APPLE: {
					PluralCategory.ONE.value: "{count} apple",
					PluralCategory.OTHER.value: "{count} apples",
				},
			},
			Language.UZ: {
				STRINGS.HELLO: "Salom!",
				PLURALS.APPLE: {
					PluralCategory.ONE.value: "{count} ta olma",
					PluralCategory.OTHER.value: "{count} ta olmalar",
				},
			},
		}

	return I18n([Language.EN, Language.UZ], translations)


def test_text_enum_requires_i18n_using_app_examples():
	# use the real application i18n bundle from src/i18n
	Text.set_i18n(app_i18n)

	t = Text(STRINGS.HELLO)
	assert str(t) == "Hello!"

	# override language to Uzbek
	t2 = Text(STRINGS.HELLO, lang=Language.UZ)
	assert t2.resolve() == "Salom!"


def test_text_pluralization_with_app_plurals():
	Text.set_i18n(app_i18n)

	one = Text(PLURALS.APPLE, count=1)
	many = Text(PLURALS.APPLE, count=3)

	assert str(one) == "1 apple" or str(one) == "{count} apple".format(count=1) or one.resolve() == "{count} apple".format(count=1)
	assert many.resolve() == "3 apples"


def test_i18n_get_requires_count_for_plural_custom():
	i18n = make_i18n()

	# requesting a plural without count should raise
	with pytest.raises(ValueError):
		i18n.get(PLURALS.APPLE)


def test_raw_string_warns_and_returns_value():
	# raw string keys should warn and return the same string
	with pytest.warns(UserWarning):
		t = Text("raw string")
		assert str(t) == "raw string"


def test_missing_language_raises_keyerror():
	i18n = make_i18n()
	# pass a different enum type to simulate unknown language
	class OTHER(Enum):
		FR = "fr"

	with pytest.raises(KeyError):
		i18n.get(STRINGS.HELLO, lang=OTHER.FR)


def test_plural_missing_forms_raises_keyerror():
	# create translations with plural lacking ONE/OTHER
	translations = {
		Language.EN: {
			STRINGS.HELLO: "Hello",
			PLURALS.APPLE: {"zero": "no items"},
		}
	}

	i18n = I18n([Language.EN], translations)
	with pytest.raises(KeyError):
		i18n.get(PLURALS.APPLE, count=1)

