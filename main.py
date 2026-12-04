import random
import asyncio
import argparse

import googletrans


LANGUAGES = {
    'sq': 'albanian',
    'am': 'amharic',
    'hy': 'armenian',
    'az': 'azerbaijani',
    'eu': 'basque',
    'be': 'belarusian',
    'bn': 'bengali',
    'bs': 'bosnian',
    'bg': 'bulgarian',
    'ca': 'catalan',
    'ceb': 'cebuano',
    'ny': 'chichewa',
    'co': 'corsican',
    'hr': 'croatian',
    'cs': 'czech',
    'da': 'danish',
    'nl': 'dutch',
    'en': 'english',
    'eo': 'esperanto',
    'et': 'estonian',
    'tl': 'filipino',
    'fi': 'finnish',
    'fr': 'french',
    'fy': 'frisian',
    'gl': 'galician',
    'ka': 'georgian',
    'de': 'german',
    'el': 'greek',
    'ht': 'haitian creole',
    'ha': 'hausa',
    'haw': 'hawaiian',
    'iw': 'hebrew',
    'he': 'hebrew',
    'hmn': 'hmong',
    'hu': 'hungarian',
    'is': 'icelandic',
    'ig': 'igbo',
    'id': 'indonesian',
    'ga': 'irish',
    'it': 'italian',
    'ja': 'japanese',
    'jw': 'javanese',
    'kk': 'kazakh',
    'km': 'khmer',
    'ku': 'kurdish (kurmanji)',
    'ky': 'kyrgyz',
    'lo': 'lao',
    'la': 'latin',
    'lv': 'latvian',
    'lt': 'lithuanian',
    'lb': 'luxembourgish',
    'mk': 'macedonian',
    'mg': 'malagasy',
    'ms': 'malay',
    'ml': 'malayalam',
    'mt': 'maltese',
    'mi': 'maori',
    'mr': 'marathi',
    'mn': 'mongolian',
    'no': 'norwegian',
    'ps': 'pashto',
    'fa': 'persian',
    'pt': 'portuguese',
    'ro': 'romanian',
    'ru': 'russian',
    'sm': 'samoan',
    'gd': 'scots gaelic',
    'sr': 'serbian',
    'st': 'sesotho',
    'sd': 'sindhi',
    'sk': 'slovak',
    'sl': 'slovenian',
    'so': 'somali',
    'es': 'spanish',
    'su': 'sundanese',
    'sw': 'swahili',
    'sv': 'swedish',
    'tg': 'tajik',
    'ta': 'tamil',
    'te': 'telugu',
    'th': 'thai',
    'tr': 'turkish',
    'uk': 'ukrainian',
    'ur': 'urdu',
    'ug': 'uyghur',
    'uz': 'uzbek',
    'vi': 'vietnamese',
    'cy': 'welsh',
    'xh': 'xhosa',
    'yi': 'yiddish',
}


async def translate_text(translator, text, destination_language):
    result = translator.translate(text, dest=destination_language)
    if asyncio.iscoroutine(result):
        result = await result
    return result.text


async def scramble_text(
    text,
    languages,
    translation_count=15,
    final_language="en",
    delay_seconds=0.5,
    show_steps=False,
):
    language_codes = list(languages)
    phrase = text

    async with googletrans.Translator() as translator:
        for index in range(translation_count):
            language = random.choice(language_codes)
            phrase = await translate_text(translator, phrase, language)

            if show_steps:
                print(f"{index + 1}/{translation_count} -> {language} ({languages[language]})")
                print(phrase)
                print()

            if delay_seconds > 0:
                await asyncio.sleep(delay_seconds)

        return await translate_text(translator, phrase, final_language)


def parse_args():
    parser = argparse.ArgumentParser(
        description="Scramble text by translating it through random languages, then back to English."
    )
    parser.add_argument("text", nargs="*", help="Text to scramble. If omitted, you will be prompted.")
    parser.add_argument(
        "-n",
        "--translations",
        type=int,
        default=20,
        help="Number of random translation steps to run. Default: %(default)s.",
    )
    parser.add_argument(
        "-o",
        "--output-language",
        default="en",
        help="Final output language code. Default: en.",
    )
    parser.add_argument(
        "--delay",
        type=float,
        default=0.5,
        help="Delay between translation requests in seconds. Default: 0.5.",
    )
    parser.add_argument(
        "--show-steps",
        action="store_true",
        help="Print each intermediate translation.",
    )
    return parser.parse_args()


async def main():
    args = parse_args()
    text = " ".join(args.text).strip()

    if not text:
        text = input("Enter text to scramble: ").strip()

    if not text:
        raise SystemExit("No text provided.")

    if args.translations < 1:
        raise SystemExit("Translation count must be at least 1.")

    try:
        result = await scramble_text(
            text,
            LANGUAGES,
            translation_count=args.translations,
            final_language=args.output_language,
            delay_seconds=args.delay,
            show_steps=args.show_steps,
        )
    except Exception as exc:
        raise SystemExit(
            "Translation failed. Check your internet connection, try a larger "
            f"--delay, or run fewer translations. Details: {exc}"
        )

    print(result)


if __name__ == "__main__":
    asyncio.run(main())
