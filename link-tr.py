#!/usr/bin/env python3

import shutil
from pathlib import Path

SOURCE_ROOT = Path("~/source/repo/mission/quran").expanduser()
DEST_ROOT = Path("~/source/repo/kalamullah/quran").expanduser()

LINKS = [
    "/fahras.html",
    "/shouba/fahras.html",
    "/warsh/fahras.html",
    "/qaloon/fahras.html",
    "/alsosi/fahras.html",
    "/qumbul/fahras.html",
    "/aldoori/fahras.html",
    "/albazzi/fahras.html",
    "/Download-Quran-mp3.html",
    "/qura.html",
    "/quran-khashie.html",
    "/Radio-Quran-Cairo.html",
    "/download-surahs-quran-mp3.html",
    "/Hadiths.html",
    "/Encyclopedia-Sahih-Prophetic-Hadiths.html",
    "/Books-hadith.html",
    "/Dua-and-Dhikr.html",
    "/quran-search/",
    "/quran-search/quran.html",
    "/quran-search/chapter.html",
    "/Ahzab-alquran.html",
    "/pages.html",
    "/quran-pdf.html",
    "/Tajweed/",
    "/Surah-translation/",
    "/irabu-alquran.html",
    "/virtues-quran.html",
    "/tafseer-alquran.html",
    "/99-Names-of-Allah-with-Meaning.html",
    "/tafsir-ibn-kathir/",
    "/tafsir-tabari/",
    "/tafsir-alqurtubi/",
    "/tafsir-mokhtasar/",
    "/tafsir-assadi/",
    "/tafsir-shawkani/",
    "/tafsir-shanqiti/",
    "/page/",
    "/quran-expressed/",
    "/quran-ar.html",
    "/quran-mp3-ar.html",
    "/quran-pdf-ar.html",
    "/hifz-ar.html",
    "/quran-quiz-ar.html",
    "/verse-of-the-day-ar.html",
    "/mushaf-page-1-ar.html",
    "/search-ar.html",
    "/mutashabihat-ar.html",
    "/mushaf-qeraat-index.html",
    "/mushaf-tajweed-index.html",
    "/quran-word.php",
    "/Arabic-names.html",
    "/quran-en.html",
    "/quran-bn.html",
    "/quran-ur.html",
    "/quran-fr.html",
    "/quran-fa.html",
    "/quran-ru.html",
    "/quran-tr.html",
    "/English/",
    "/Andonesy/",
    "/Urdu/",
    "/Bengali/",
]

copied = 0
missing = 0

for link in LINKS:
    relative = link.lstrip("/")

    src = SOURCE_ROOT / relative
    dst = DEST_ROOT / relative

    try:
        if src.is_dir():

            if dst.exists():
                shutil.rmtree(dst)

            dst.parent.mkdir(parents=True, exist_ok=True)

            shutil.copytree(src, dst)

            print(f"[DIR ] {relative}")
            copied += 1

        elif src.is_file():

            dst.parent.mkdir(parents=True, exist_ok=True)

            shutil.copy2(src, dst)

            print(f"[FILE] {relative}")
            copied += 1

        else:
            print(f"[MISS] {relative}")
            missing += 1

    except Exception as e:
        print(f"[ERR ] {relative}: {e}")

print("\n--------------------------------")
print(f"Copied : {copied}")
print(f"Missing: {missing}")
print("--------------------------------")
