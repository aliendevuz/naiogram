from naiogram.i18n.PluralCategory import PluralCategory
from ..keys import STRINGS, PLURALS


uz = {

    STRINGS.HELLO: "Salom!",
    STRINGS.BOT_STARTED: "Bot ishga tushirildi!",
    
    PLURALS.APPLE: {
        PluralCategory.ONE: "{count} ta olma",
        PluralCategory.OTHER: "{count} ta olmalar"
    },
    PLURALS.USER_COUNT: {
        PluralCategory.ONE: "{count} foydalanuvchi",
        PluralCategory.OTHER: "{count} foydalanuvchilar"
    }
}
