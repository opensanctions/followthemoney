from typing import TYPE_CHECKING, ClassVar

from rigour.langs import iso_639_alpha3

from followthemoney.settings import get_env_list
from followthemoney.types.common import EnumType, EnumValues
from followthemoney.util import defer as _
from followthemoney.util import gettext

if TYPE_CHECKING:
    from followthemoney.proxy import EntityProxy


LANGUAGE_NAMES = {
    "afr": _("Afrikaans"),
    "amh": _("Amharic"),
    "ara": _("Arabic"),
    "aze": _("Azerbaijani"),
    "bel": _("Belarusian"),
    "ben": _("Bangla"),
    "bos": _("Bosnian"),
    "bul": _("Bulgarian"),
    "cat": _("Catalan"),
    "ces": _("Czech"),
    "cnr": _("Montenegrin"),
    "dan": _("Danish"),
    "deu": _("German"),
    "ell": _("Greek"),
    "eng": _("English"),
    "est": _("Estonian"),
    "fas": _("Persian"),
    "fil": _("Filipino"),
    "fin": _("Finnish"),
    "fra": _("French"),
    "gle": _("Irish"),
    "heb": _("Hebrew"),
    "hin": _("Hindi"),
    "hrv": _("Croatian"),
    "hun": _("Hungarian"),
    "hye": _("Armenian"),
    "ind": _("Indonesian"),
    "isl": _("Icelandic"),
    "ita": _("Italian"),
    "jpn": _("Japanese"),
    "kan": _("Kannada"),
    "kat": _("Georgian"),
    "kaz": _("Kazakh"),
    "khm": _("Khmer"),
    "kir": _("Kyrgyz"),
    "kor": _("Korean"),
    "lao": _("Lao"),
    "lav": _("Latvian"),
    "lit": _("Lithuanian"),
    "ltz": _("Luxembourgish"),
    "mkd": _("Macedonian"),
    "mlt": _("Maltese"),
    "mon": _("Mongolian"),
    "msa": _("Malay"),
    "mul": _("Multiple languages"),
    "mya": _("Burmese"),
    "nep": _("Nepali"),
    "nld": _("Dutch"),
    "nor": _("Norwegian"),
    "pol": _("Polish"),
    "por": _("Portuguese"),
    "pus": _("Pashto"),
    "ron": _("Romanian"),
    "rus": _("Russian"),
    "sin": _("Sinhala"),
    "slk": _("Slovak"),
    "slv": _("Slovenian"),
    "spa": _("Spanish"),
    "sqi": _("Albanian"),
    "srp": _("Serbian"),
    "swa": _("Swahili"),
    "swe": _("Swedish"),
    "tam": _("Tamil"),
    "tel": _("Telugu"),
    "tgk": _("Tajik"),
    "tgl": _("Tagalog"),
    "tha": _("Thai"),
    "tuk": _("Turkmen"),
    "tur": _("Turkish"),
    "ukr": _("Ukrainian"),
    "urd": _("Urdu"),
    "uzb": _("Uzbek"),
    "vie": _("Vietnamese"),
    "zho": _("Chinese"),
}


class LanguageType(EnumType):
    """A human written language. This list is arbitrarily limited for some
    weird upstream technical reasons, but we'll happily accept pull requests
    for additional languages once there is a specific need for them to be
    supported."""

    name = "language"
    group = "languages"
    label = _("Language")
    plural = _("Languages")
    matchable = False
    max_length = 16

    # Language whitelist
    LANGUAGES: ClassVar[list[str]] = [
        "afr",
        "amh",
        "ara",
        "aze",
        "bel",
        "ben",
        "bos",
        "bul",
        "cat",
        "ces",
        "cnr",
        "dan",
        "deu",
        "ell",
        "eng",
        "est",
        "fas",
        "fil",
        "fin",
        "fra",
        "gle",
        "heb",
        "hin",
        "hrv",
        "hun",
        "hye",
        "ind",
        "isl",
        "ita",
        "jpn",
        "kan",
        "kat",
        "kaz",
        "khm",
        "kir",
        "kor",
        "lao",
        "lav",
        "lit",
        "ltz",
        "mkd",
        "mlt",
        "mon",
        "msa",
        "mul",
        "mya",
        "nep",
        "nld",
        "nor",
        "pol",
        "por",
        "pus",
        "ron",
        "rus",
        "sin",
        "slk",
        "slv",
        "spa",
        "sqi",
        "srp",
        "swa",
        "swe",
        "tam",
        "tel",
        "tgk",
        "tgl",
        "tha",
        "tuk",
        "tur",
        "ukr",
        "urd",
        "uzb",
        "vie",
        "zho",
    ]
    LANGUAGES = get_env_list("FTM_LANGUAGES", LANGUAGES)
    LANGUAGES = [lang.lower().strip() for lang in LANGUAGES]

    def _locale_names(self, locale: str) -> EnumValues:
        # Languages added via FTM_LANGUAGES have no name and show their code:
        return {
            lang: gettext(LANGUAGE_NAMES[lang]) if lang in LANGUAGE_NAMES else lang
            for lang in self.LANGUAGES
        }

    def clean_text(
        self,
        text: str,
        fuzzy: bool = False,
        format: str | None = None,
        proxy: "EntityProxy | None" = None,
    ) -> str | None:
        code = iso_639_alpha3(text)
        if code not in self.LANGUAGES:
            return None
        return code
