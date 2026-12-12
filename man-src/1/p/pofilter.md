---

title: "pofilter(1)"
name: "pofilter"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pofilter/"
description: "pofilter – Perform quality checks on Gettext PO, XLIFF and TMX localization files."
---

<p> pofilter &#8211; Perform quality checks on Gettext PO, XLIFF and TMX localization files.</p>
<h2>SYNOPSIS</h2>
<p> <code>pofilter </code>[--version] [-h|&#8211;help] [--manpage] [--progress <i>PROGRESS</i>] [--errorlevel <i>ERRORLEVEL</i>] [-i|&#8211;input] <i>INPUT</i> [-x|&#8211;exclude <i>EXCLUDE</i>] [-o|&#8211;output] <i>OUTPUT</i> [-l|&#8211;listfilters] [--review] [--noreview] [--fuzzy] [--nofuzzy] [--nonotes] [--autocorrect] [--language <i>LANG</i>] [--openoffice] [--mozilla] [--drupal] [--gnome] [--kde] [--wx] [--excludefilter <i>FILTER</i>] [-t|&#8211;test <i>FILTER</i>] [--notranslatefile <i>FILE</i>] [--musttranslatefile <i>FILE</i>] [--validcharsfile <i>FILE</i>]</p>
<h2>DESCRIPTION</h2>
<p> Snippet files are created whenever a test fails. These can be examined, corrected and merged back into the originals using pomerge. </p>
<p> See: <a rel="nofollow" href="http://docs.translatehouse.org/projects/translate-toolkit/en/latest/commands/pofilter.html">http://docs.translatehouse.org/projects/translate-toolkit/en/latest/commands/pofilter.html</a> for examples and usage instructions and <a rel="nofollow" href="http://docs.translatehouse.org/projects/translate-toolkit/en/latest/commands/pofilter_tests.html">http://docs.translatehouse.org/projects/translate-toolkit/en/latest/commands/pofilter_tests.html</a> for full descriptions of all tests.</p>
<h2>OPTIONS</h2>
<dl>
<dt>--version</dt>
<dd> show program&#8217;s version number and exit</dd>
<dt>-h/&#8211;help</dt>
<dd> show this help message and exit</dd>
<dt>--manpage</dt>
<dd> output a manpage based on the help</dd>
<dt>--progress</dt>
<dd> show progress as: dots, none, bar, names, verbose</dd>
<dt>--errorlevel</dt>
<dd> show errorlevel as: none, message, exception, traceback</dd>
<dt>-i/&#8211;input</dt>
<dd> read from INPUT in tmx, xlf, pot, xliff, po formats</dd>
<dt>-x/&#8211;exclude</dt>
<dd> exclude names matching EXCLUDE from input paths</dd>
<dt>-o/&#8211;output</dt>
<dd> write to OUTPUT in tmx, xlf, pot, po, xliff formats</dd>
<dt>-l/&#8211;listfilters</dt>
<dd> list filters available</dd>
<dt>--review</dt>
<dd> include units marked for review (default)</dd>
<dt>--noreview</dt>
<dd> exclude units marked for review</dd>
<dt>--fuzzy</dt>
<dd> include units marked fuzzy (default)</dd>
<dt>--nofuzzy</dt>
<dd> exclude units marked fuzzy</dd>
<dt>--nonotes</dt>
<dd> don&#8217;t add notes about the errors</dd>
<dt>--autocorrect</dt>
<dd> output automatic corrections where possible rather than describing issues</dd>
<dt>--language</dt>
<dd> set target language code (e.g. af-ZA) [required for spell check and recommended in general]</dd>
<dt>--openoffice</dt>
<dd> use the standard checks for OpenOffice translations</dd>
<dt>--mozilla</dt>
<dd> use the standard checks for Mozilla translations</dd>
<dt>--drupal</dt>
<dd> use the standard checks for Drupal translations</dd>
<dt>--gnome</dt>
<dd> use the standard checks for Gnome translations</dd>
<dt>--kde</dt>
<dd> use the standard checks for KDE translations</dd>
<dt>--wx</dt>
<dd> use the standard checks for wxWidgets translations</dd>
<dt>--excludefilter</dt>
<dd> don&#8217;t use FILTER when filtering</dd>
<dt>-t/&#8211;test</dt>
<dd> only use test FILTERs specified with this option when filtering</dd>
<dt>--notranslatefile</dt>
<dd> read list of untranslatable words from FILE (must not be translated)</dd>
<dt>--musttranslatefile</dt>
<dd> read list of translatable words from FILE (must be translated)</dd>
<dt>--validcharsfile</dt>
<dd> read list of all valid characters from FILE (must be in UTF-8) </dd>
</dl>
