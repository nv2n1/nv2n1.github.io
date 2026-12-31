---

title: "oo2po(1)"
name: "oo2po"
section: "1"
letter: "o"
url: "/docs/linux/man/1-oo2po/"
description: "oo2po – Convert an OpenOffice.org (SDF) localization file to Gettext PO localization files."
---

<p>oo2po – Convert an OpenOffice.org (SDF) localization file to Gettext PO localization files.</p> <h2>SYNOPSIS</h2>
<pre><code>oo2po [--version] [-h|--help] [--manpage] [--progress PROGRESS] [--errorlevel ERRORLEVEL] [-i|--input] INPUT [-x|--exclude EXCLUDE] [-o|--output] OUTPUT [-S|--timestamp] [-P|--pot] [-l|--language LANG] [--source-language LANG] [--nonrecursiveinput] [--duplicates DUPLICATESTYLE] [--multifile MULTIFILESTYLE]</code></pre><h2>DESCRIPTION</h2>
<p>See: http://docs.translatehouse.org/projects/translate-toolkit/en/latest/commands/oo2po.html for examples and usage instructions.</p> <h2>OPTIONS</h2>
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
<dd>read from INPUT in oo, sdf formats</dd> 
<dt>-x/--exclude</dt> 
<dd>exclude names matching EXCLUDE from input paths</dd> 
<dt>-o/--output</dt> 
<dd>write to OUTPUT in po, pot formats</dd> 
<dt>-S/--timestamp</dt> 
<dd>skip conversion if the output file has newer timestamp</dd> 
<dt>-P/--pot</dt> 
<dd>output PO Templates (.pot) rather than PO files (.po)</dd> 
<dt>-l/--language</dt> 
<dd>set target language to extract from oo file (e.g. af-ZA)</dd> 
<dt>--source-language</dt> 
<dd>set source language code (default en-US)</dd> 
<dt>--nonrecursiveinput</dt> 
<dd>don't treat the input oo as a recursive store</dd> 
<dt>--duplicates</dt> 
<dd>what to do with duplicate strings (identical source text): merge, msgctxt (default: 'msgctxt')</dd> 
<dt>--multifile</dt> 
<dd>how to split po/pot files (single, toplevel or onefile)</dd>
</dl>
