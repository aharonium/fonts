# Sofer fonts

Hebrew fonts for printing sefarim with full nikud and ta'amim, made for
[Sofer](https://soferbooks.com), which prints custom sefarim to order. Free to use, share and change
under the GNU GPL version 2 with the font exception (see "Licence" below).

| Font | Files | What it is |
|---|---|---|
| **Vilna Sofer** | `fonts/VilnaSofer.ttf`, `fonts/VilnaSofer-Bold.ttf` | The look of a classic printed sefer - Sofer's standard face |
| **Vilna Classic** | `fonts/VilnaClassic.ttf`, `fonts/VilnaClassic-Bold.ttf` | Culmus' Drugulin CLM letters |
| **Frank Sofer** | `fonts/FrankSofer.ttf`, `fonts/FrankSofer-Bold.ttf` | A classic Frank Ruehl-style book face |
| **Hadassah** | `fonts/Hadassah.ttf`, `fonts/Hadassah-Bold.ttf` | Culmus' Hadasim CLM letters |
| **Mekorot Rashi** | `fonts/MekorotRashi.ttf`, `fonts/MekorotRashi-Bold.ttf` | Rashi script (Mekorot letters) - see "Licence" below |
| **Sofer Stam Ashkenaz** | `fonts/SoferStamAshkenaz.ttf` | Ashkenazi Sefer Torah script with nikud and ta'amim |
| **Sofer Stam Sefarad** | `fonts/SoferStamSefarad.ttf` | Sefardi Sefer Torah script with nikud and ta'amim |
| **Sofer Stam Sefarad Classic** | `fonts/SoferStamSefaradClassic.ttf` | The earlier Sefardi Sefer Torah script (Culmus' Stam Sefarad CLM letters) |

Every font has the same nikud and ta'amim, placed for its own letters.

`modified/` holds other projects' fonts as Sofer changed them (kamatz katan, shva na, dagesh chazak,
the meteg); `modified/CHANGES.md` lists the changes.

## What is special about them

- **No collisions, down to 10 pt.** Every word of Tanach and of the siddurim was checked in each
  font: no vowel, ta'am or meteg touches a letter or another mark. In the Sefer Torah fonts the
  marks are kept clear of the crowns (tagin) and the letters' tails.
- **Each ta'am in its proper place**, the prepositive and postpositive ones included.
- **Shva na and dagesh chazak** (Unicode U+05C8 and U+05C9): the dot drawn square. A shva followed
  by U+FB1E also gives the shva na.
- **Kamatz katan** (U+05C7) with a bolder drop, easy to tell from a kamatz gadol.
- **Vowels placed by each letter's shape** (ה ח ת ט ש ר ד ק ...), with the meteg right beside its vowel.
- **Sefer Torah script with nikud**, the same height as the book faces, so both can share a page.

## Recent changes

- **2026-12-02.** ירושלים spelled with a chirik on the final ם (יְרוּשָׁלַ͏ִם, יְרוּשָׁלָֽ͏ִם) and ירושלמה with a
  shva after the joiner: the extra vowel is now set under the gap between the ל and the ם / מ, level with the
  kamatz or patach, and moved just clear when a ta'am or meteg is under the ל too. In Frank Sofer, Vilna Sofer,
  Vilna Classic, Hadassah, Mekorot Rashi and both Sefer Torah fonts (regular and bold); only the mark
  placement changed. Checked over every word of Tanach and the siddurim: nothing touching that was not
  before, every ירושלם form clear.
- **2026-12-01.** Vilna Sofer, new version: ב's heel a little longer so it is told from כ at a glance,
  ב and כ sharing one flat roof, מ as wide as ב, a gentler curve on ק's roof, the dagesh centred in
  בּ כּ מּ and the vowel under ת centred, and in the bold more room between the letters and the marks
  so small print (8-10 pt) stays clear. In Vilna Sofer, Vilna Classic, Hadassah, Mekorot Rashi and both
  Sefer Torah fonts, the maqaf, sof pasuk, geresh, gershayim and quotation marks are set to each font's
  own letters (the maqaf level with the letters' tops, the sof pasuk on the line). Checked over every
  word of Tanach and the siddurim: nothing touches.
- **2026-11-30.** Vilna Sofer rebuilt from the printed sefer's look (wider, squarer letters).
- **2026-11-27.** Sofer Stam Sefarad: new Sefardi Sefer Torah letters drawn for Sofer; the earlier one
  kept as Sofer Stam Sefarad Classic.

## Credits

- The nikud and ta'amim of every font come from Ben Denckla's **Taamey D**
  ([hbofonts](https://bdenckla.github.io/hbofonts/)), made from Yoram Gnat's **Taamey Frank CLM**.
  Frank Sofer is Taamey D renamed, as its licence reserves the name.
- Letters from Yoram Gnat's Culmus fonts ([Culmus](https://culmus.sourceforge.io)): Drugulin CLM,
  Hadasim CLM, Stam Ashkenaz CLM, Stam Sefarad CLM; and from Google's
  [Mekorot](https://github.com/googlefonts/mekorot).

The original copyright notices are in `licenses/`.

## Licence

GNU General Public License version 2 (`LICENSE`), **with the font exception**: you may embed these
fonts in a document (a PDF, a printed book) without that document falling under the GPL. If you
change a font and share it, share it under the same licence, and give it another name if you start
from Frank Sofer (Taamey D's reserved name).

> As a special exception, if you create a document which uses this font, and embed this font or
> unaltered portions of this font into the document, this font does not by itself cause the
> resulting document to be covered by the GNU General Public License. This exception does not
> however invalidate any other reasons why the document might be covered by the GNU General Public
> License. If you modify this font, you may extend this exception to your version of the font, but
> you are not obligated to do so. If you do not wish to do so, delete this exception statement from
> your version.

**Mekorot Rashi**: its letters are under the SIL Open Font License 1.1 (`licenses/MEKOROT-OFL.txt`)
and its marks under GPL-2 with the font exception; both notices apply.

The fonts in `modified/` keep their own makers' licences (`licenses/`).
