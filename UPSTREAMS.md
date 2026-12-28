# Where the fonts come from

Made from `upstreams.json` by `scripts/sync_upstreams.py --table`. Edit that file, not this one.

Every week a GitHub job compares this pack with the projects below and, if something changed, opens a pull request. Nothing changes in the pack until the pull request is merged.

## Updates proposed automatically

| Fonts | Upstream | Upstream activity | Pack / upstream version | Notes |
|---|---|---|---|---|
| Vilna Sofer, Vilna Classic, Frank Sofer, Hadassah, Mekorot Rashi, Sofer Stam Ashkenaz, Sofer Stam Sefarad and Sefarad Classic, and the Sofer versions of Keter Aram Tsova, Keter YG, Shofar, Taamey Ashkenaz and Taamey David | [soferbooks/sofer-fonts](https://github.com/soferbooks/sofer-fonts) | Active (Dec 2026) | version field stays 0.931; compared by file | Maintained by Mordechai Shaliehsaboo. Names are sometimes reused for new letters, so look at the fonts before merging. The fonts under "skip" are Sofer versions this pack does not carry. |

## Ready to add

| Fonts | Upstream | Upstream activity | Pack / upstream version | Notes |
|---|---|---|---|---|
| TzviScript Block and Cursive (16 fonts) | [Hbleiberg/TzviScript](https://github.com/Hbleiberg/TzviScript) | Active, new (Dec 2026) | — / Block 1.006, Cursive 1.003 | Harrison Bleiberg, SIL OFL 1.1 with Reserved Font Names. To add: change "pending" to "sync" in upstreams.json and run the check. |

## Watched, updated by hand

| Fonts | Upstream | Upstream activity | Pack / upstream version | Notes |
|---|---|---|---|---|
| Aharoni, Caladings, David, Drugulin, Ellinia, Frank Ruehl, Hadasim, Keter YG, Miriam, Miriam Mono, Nachlieli, Shofar, Simple, Stam Ashkenaz, Stam Sefarad, Yehuda (all CLM) | [Culmus/hebrew-fonts](https://github.com/Culmus/hebrew-fonts) | Occasional (Aug 2024) | 0.140 / 0.140 | Maxim Iorsh's own repository. It holds FontForge sources, not finished fonts, so take the fonts from the SourceForge release. Improvements to Simple CLM can be offered here as a pull request. |
| Anka, Comix No2, Dorian, Farissol, Gan, Gladia, Hillel, Horev, Journal, Ktav Yad, Lulav, Ozrad, Trashim (all CLM) | [Culmus/fancy-fonts](https://github.com/Culmus/fancy-fonts) | Empty so far (May 2025) |  | Set up by Maxim Iorsh, with only a licence file in it. Watched in case fonts arrive. |
| Taamey Frank CLM, and the marks of every Sofer font | [bdenckla/MAM-basics](https://github.com/bdenckla/MAM-basics) | Active (Dec 2026) | 0.110 / not compared | Ben Denckla's Taamey D, a corrected Taamey Frank CLM. Not in this pack; Frank Sofer is made from it. |
| Noto Sans Hebrew, Noto Serif Hebrew, Noto Rashi Hebrew | [notofonts/hebrew](https://github.com/notofonts/hebrew) | Active (Oct 2026) | Sans 2.000 / 3.001; Serif 2.000 / 2.004; Rashi 1.001 / 1.007 | Sources only; finished fonts are attached to its releases. |
| Arimo | [googlefonts/arimo](https://github.com/googlefonts/arimo) | Active (Nov 2026) | 1.23 / 1.33 |  |
| Tinos | [googlefonts/tinos](https://github.com/googlefonts/tinos) | Active (Nov 2026) | 1.23 / 1.340 |  |
| Cousine | [googlefonts/cousine](https://github.com/googlefonts/cousine) | Active (Jun 2026) | 1.21 / 1.241 |  |
| Frank Ruhl Libre | [Fontef/frankruhllibre](https://github.com/Fontef/frankruhllibre) | Quiet (Feb 2024) | 5.000 / 6.004 |  |
| David Libre | [meirsadan/david-hofshi](https://github.com/meirsadan/david-hofshi) | Quiet (Feb 2024) | 1.000 / 1.100 |  |
| Heebo | [OdedEzer/heebo](https://github.com/OdedEzer/heebo) | Quiet (Nov 2023) | 2.001 / 3.100 |  |
| Miriam Libre | [simoncozens/miriam-libre](https://github.com/simoncozens/miriam-libre) | Quiet (Apr 2024) | 1.000 / 2.000 | The version Google Fonts uses. Michal Sahar's original (MichalSahar/Miriam-Libre) stopped at 1.000. |
| Rubik | [googlefonts/rubik](https://github.com/googlefonts/rubik) | Quiet (Jun 2023) | 2.000 / 2.300 | Now one variable font instead of ten files. |
| IBM Plex Sans Hebrew | [IBM/plex](https://github.com/IBM/plex) | Active; Hebrew unchanged since Jun 2024 | 1.1 / 1.3 |  |
| Gveret Levin | [AlefAlefAlef/gveret-levin](https://github.com/AlefAlefAlef/gveret-levin) | Quiet (Nov 2025) | 1.000 / 2.000 | Published by AlefAlefAlef itself. |
| Assistant | [TypeNetwork/Assistant](https://github.com/TypeNetwork/Assistant) | Quiet (font files); maintained | 2.001 / 3.000 | The version Google Fonts uses. Ben Nathan's original (hafontia-zz/Assistant) stopped at 2.001. |
| Amatic SC, Amatica SC | [googlefonts/AmaticSC](https://github.com/googlefonts/AmaticSC) | Quiet (Feb 2025) | 2.000 / 2.505 |  |
| Varela Round | [avrahamcornfeld/Varela-Round-Hebrew](https://github.com/avrahamcornfeld/Varela-Round-Hebrew) | Dormant (2020) | 3.000 / 3.010 |  |
| Secular One | [googlefonts/secular](https://github.com/googlefonts/secular) | Quiet (font from Jun 2023) | 1.000 / 1.002 |  |
| Fredoka One | [googlefonts/Fredoka-One](https://github.com/googlefonts/Fredoka-One) | Dormant (2022) | 2.000 / 2.001 | Renamed Fredoka, with more weights. |
| Open Sans Hebrew | [googlefonts/opensans](https://github.com/googlefonts/opensans) | Quiet (font from Nov 2023) | 2.001 / 3.003 | The Hebrew is now part of Open Sans itself. The old separate Open Sans Hebrew is finished. |
| FiraGO | [bBoxType/FiraGO](https://github.com/bBoxType/FiraGO) | Quiet (Nov 2025) | 1.001 / 1.001 |  |
| Hatkafa | [profesyonal/hatkafa-font](https://github.com/profesyonal/hatkafa-font) | Active, new (Sep 2026) | 1.003 / 1.003 |  |
| Solitreo | [ladinoprojects/solitreo](https://github.com/ladinoprojects/solitreo) | Dormant (2022) | 1.100 / 1.100 |  |
| Suez One | [MichalSahar/Suez](https://github.com/MichalSahar/Suez) | Dormant (2016) | 1.000 / 1.000 |  |
| Bellefair | [shinntype/bellefair](https://github.com/shinntype/bellefair) | Dormant (2017) | 1.003 / 1.003 |  |
| E Yehoash Esther | [MarnieRM/The-Evelyn-Yehoash-s-Esther-Font](https://github.com/MarnieRM/The-Evelyn-Yehoash-s-Esther-Font) | Dormant (Mar 2023) | 1.000 / not compared |  |
| Keter YG | [ibleaman/Keter-YG](https://github.com/ibleaman/Keter-YG) | Dormant (2018) | 0.103yg / 0.062 | Isaac Bleaman's branch of Yoram Gnat's font, which adds Yiddish. Not the original. |
| Mekorot Rashi, Mekorot Vilna | [googlefonts/mekorot](https://github.com/googlefonts/mekorot) | Active (Nov 2026) | 0.100 / 2.000 | Rebuilt by Google Fonts under the OFL. The old SourceForge files are kept there under archive/. |
| Cardo | [ryanfb/Cardo](https://github.com/ryanfb/Cardo) | Dormant (2015) | 1.045 / not compared | A mirror; David Perry's own site is the source. |
| OSP Le Patin Helvète | [osp/osp.foundry.le-patin-helvete](https://github.com/osp/osp.foundry.le-patin-helvete) | Dormant (2014) | 0.9 / 0.9 | A mirror kept by OSP. |
| Gentium Plus | [silnrsi/font-gentium](https://github.com/silnrsi/font-gentium) | Active (Dec 2026) | 1.504 / 7.000 | Not Hebrew. SIL's own repository; finished fonts are attached to its releases. |
| Charis SIL | [silnrsi/font-charis](https://github.com/silnrsi/font-charis) | Active (Dec 2026) | not compared | Not Hebrew. SIL's own repository; finished fonts are attached to its releases. |
| Andika | [silnrsi/font-andika](https://github.com/silnrsi/font-andika) | Active (Dec 2026) | not compared | Not Hebrew. SIL's own repository; finished fonts are attached to its releases. |
| Doulos SIL | [silnrsi/font-doulos](https://github.com/silnrsi/font-doulos) | Quiet (Oct 2025) | not compared | Not Hebrew. SIL's own repository; finished fonts are attached to its releases. |
| Abyssinica SIL | [silnrsi/font-abyssinica](https://github.com/silnrsi/font-abyssinica) | Active (Nov 2026) | not compared | Not Hebrew. SIL's own repository; finished fonts are attached to its releases. |
| Scheherazade | [silnrsi/font-scheherazade](https://github.com/silnrsi/font-scheherazade) | Active (Dec 2026) | 1.005 / not compared | Not Hebrew. SIL's own repository; finished fonts are attached to its releases. |
| Lateef | [silnrsi/font-lateef](https://github.com/silnrsi/font-lateef) | Active (Dec 2026) | 1.001 / 4.400 | Not Hebrew. SIL's own repository; finished fonts are attached to its releases. |
| Amiri | [aliftype/amiri](https://github.com/aliftype/amiri) | Active (Apr 2026) | 0.108 / 1.003 | Not Hebrew. |
| Comic Neue | [crozynski/comicneue](https://github.com/crozynski/comicneue) | Dormant (2020) | 1.000 / 2.51 | Not Hebrew. |

## No upstream repository found

Searched on GitHub, by name and author, in December 2026. GitLab and Codeberg were only covered through web search. Corrections are welcome.

| Fonts | Known source |
|---|---|
| Shlomo, Shlomo Stam, Shlomo SemiStam | Shlomo Orbach: sites.google.com/site/orlaeinayim |
| Ezra SIL | software.sil.org/ezra (finished; SIL has no public repository for it) |
| Dyslexia Hebrew | Jake Shoag: dyslex-kriyah.com |
| Alef | alef.hagilda.com (only repackagings on GitHub) |
| Keter Aram Tsova, Taamey Ashkenaz, Taamey David, Makabi YG, Shmulik, Frank Curled Lamed, Hebrew Samaritan and the ancient Semitic scripts (Yoram Gnat) | culmus.sourceforge.io |
| Linux Libertine, Linux Biolinum | SourceForge (finished in 2012). A living successor under another name: github.com/alerque/libertinus |
| FreeSans, FreeSerif, FreeMono | gnu.org/software/freefont (GNU Savannah; only mirrors on GitHub) |
| M+ 1p | The current M+ fonts (github.com/coz-m/MPLUS_FONTS) have no Hebrew, so do not update to them |
| Meldo Rashi, Meldo Solitreo | Nathan Gross: documentingjudeospanish.com |
| BenOr Rashi | David ben Or: sefaradizo.org |
| Shuneet | Michael Cunliffe Thompson: cunliffethompson.com |
| Mashkit, Refoyl, Nachlaot | Raphael Finkel: cs.uky.edu/~raphael/yiddish.html |
| Noot, Ptil, Carmelit | Amos Jerbi: amosjerbi.com |
| Carmela, Cryptic A | Nir Yenni |
| 2Q5, 4Q101, 4Q416, 4Q417, 4Q418, 4Q503 | University of Haifa, Scripta Qumranica Electronica (its GitHub account shows a database, no font repository found) |
| Romm Vilna | Ilan Elovitz |
| Reuben | Baruch Sienna |
| Nesher Gadol, Nesher Katon | Isaac Gantwerk Mayer |
| Felix007 | Felix Wasserstein |
| Asakim, Dragon, Nehama, Paskol | Printer Killer: Open Font Library |
| Migdal HaEmeq, Miri, Retro Perspective, Stop Motion, Tnua Libre | Elad Mordechai Mizrahi: Open Font Library |
| Looks Like S'pht, Squarish Sans CT, Hananiah | Christtrekker: SourceForge |
| Pfennig, Judson, Triod Postnaja | Daniel Johnson (site gone; archived) |
