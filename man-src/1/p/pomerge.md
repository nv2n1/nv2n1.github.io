---

title: "pomerge(1)"
name: "pomerge"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pomerge/"
description: "pomerge – Merges XLIFF and Gettext PO localization files."
---

<p>pomerge – Merges XLIFF and Gettext PO localization files.</p> <h2>SYNOPSIS</h2>
<pre><code>pomerge [--version] [-h|--help] [--manpage] [--progress PROGRESS] [--errorlevel ERRORLEVEL] [-i|--input] INPUT [-x|--exclude EXCLUDE] [-o|--output] OUTPUT [-t|--template TEMPLATE] [-S|--timestamp] [--mergeblanks] [--mergefuzzy] [--mergecomments]</code></pre><h2>DESCRIPTION</h2>
<p>Snippet file produced by e.g. :doc:`pogrep &lt;/commands/pogrep&gt;` and updated by a translator can be merged back into the original files.</p>
<p>See: http://docs.translatehouse.org/projects/translate-toolkit/en/latest/commands/pomerge.html for examples and usage instructions.</p> <h2>OPTIONS</h2>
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
<dd>read from INPUT in po, pot, pot, xlf, xliff formats</dd> 
<dt>-x/--exclude</dt> 
<dd>exclude names matching EXCLUDE from input paths</dd> 
<dt>-o/--output</dt> 
<dd>write to OUTPUT in po, pot, pot, xlf, xliff formats</dd> 
<dt>-t/--template</dt> 
<dd>read from TEMPLATE in po, pot, pot, xlf, xliff formats</dd> 
<dt>-S/--timestamp</dt> 
<dd>skip conversion if the output file has newer timestamp</dd> 
<dt>--mergeblanks</dt> 
<dd>whether to overwrite existing translations with blank translations (yes/no). Default is yes.</dd> 
<dt>--mergefuzzy</dt> 
<dd>whether to consider fuzzy translations from input (yes/no). Default is yes.</dd> 
<dt>--mergecomments</dt> 
<dd>whether to merge comments as well as translations (yes/no). Default is yes.</dd>
</dl>
