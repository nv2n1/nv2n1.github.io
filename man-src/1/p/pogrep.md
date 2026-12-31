---

title: "pogrep(1)"
name: "pogrep"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pogrep/"
description: "pogrep – Grep XLIFF, Gettext PO and TMX localization files."
---

<p>pogrep – Grep XLIFF, Gettext PO and TMX localization files.</p> <h2>SYNOPSIS</h2>
<pre><code>pogrep [--version] [-h|--help] [--manpage] [--progress PROGRESS] [--errorlevel ERRORLEVEL] [-i|--input] INPUT [-x|--exclude EXCLUDE] [-o|--output] OUTPUT [--search SEARCHPARTS] [-I|--ignore-case] [-e|--regexp] [-v|--invert-match] [--accelerator ACCELERATOR] [-k|--keep-translations]</code></pre><h2>DESCRIPTION</h2>
<p>Matches are output to snippet files of the same type which can then be reviewed and later merged using :doc:`pomerge &lt;/commands/pomerge&gt;`.</p>
<p>See: http://docs.translatehouse.org/projects/translate-toolkit/en/latest/commands/pogrep.html for examples and usage instructions.</p> <h2>OPTIONS</h2>
<dl> 
<dt>--version</dt> 
<dd>show program's version number and exit</dd> 
<dt>-h/--help</dt> 
<dd>show this help message and exit</dd> 
<dt>--manpage</dt> 
<dd>output a manpage based on the help</dd> 
<dt>--progress</dt> 
<dd>show progress as: dots, none, bar, names, verbose</dd> 
<dt>--errorlevel</dt> 
<dd>show errorlevel as: none, message, exception, traceback</dd> 
<dt>-i/--input</dt> 
<dd>read from INPUT in gmo, mo, po, pot, tmx, xlf, xlff, xliff formats</dd> 
<dt>-x/--exclude</dt> 
<dd>exclude names matching EXCLUDE from input paths</dd> 
<dt>-o/--output</dt> 
<dd>write to OUTPUT in gmo, mo, po, pot, tmx, xlf, xlff, xliff formats</dd> 
<dt>--search</dt> 
<dd>searches the given parts (source, target, notes and locations)</dd> 
<dt>-I/--ignore-case</dt> 
<dd>ignore case distinctions</dd> 
<dt>-e/--regexp</dt> 
<dd>use regular expression matching</dd> 
<dt>-v/--invert-match</dt> 
<dd>select non-matching lines</dd> 
<dt>--accelerator</dt> 
<dd>ignores the given accelerator when matching</dd> 
<dt>-k/--keep-translations</dt> 
<dd>always extract units with translations</dd>
</dl>
