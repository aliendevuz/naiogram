from naiogram.i18n.PluralCategory import PluralCategory
from ..keys import STRINGS, PLURALS


en = {
    
    STRINGS.HELLO: "Hello!",
    STRINGS.BOT_STARTED: "Bot started!",

    PLURALS.APPLE: {
        PluralCategory.ONE: "{count} apple",
        PluralCategory.OTHER: "{count} apples"
    },
    PLURALS.USER_COUNT: {
        PluralCategory.ONE: "{count} user",
        PluralCategory.OTHER: "{count} users"
    }
}
