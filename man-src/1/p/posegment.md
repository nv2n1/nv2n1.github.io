---

title: "posegment(1)"
name: "posegment"
section: "1"
letter: "p"
url: "/docs/linux/man/1-posegment/"
description: "posegment – Segment Gettext PO, XLIFF and TMX localization files at the sentence level."
---

<p>posegment – Segment Gettext PO, XLIFF and TMX localization files at the sentence level.</p> <h2>SYNOPSIS</h2>
<pre><code>posegment [--version] [-h|--help] [--manpage] [--progress PROGRESS] [--errorlevel ERRORLEVEL] [-i|--input] INPUT [-x|--exclude EXCLUDE] [-o|--output] OUTPUT [-S|--timestamp] [-P|--pot] [-l|--language LANG] [--source-language LANG] [--keepspaces] [--only-aligned]</code></pre><h2>DESCRIPTION</h2>
<p>See: http://docs.translatehouse.org/projects/translate-toolkit/en/latest/commands/posegment.html for examples and usage instructions.</p> <h2>OPTIONS</h2>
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
<dd>read from INPUT in po, pot, tmx, xlf, xliff formats</dd> 
<dt>-x/--exclude</dt> 
<dd>exclude names matching EXCLUDE from input paths</dd> 
<dt>-o/--output</dt> 
<dd>write to OUTPUT in po, pot, tmx, xlf, xliff formats</dd> 
<dt>-S/--timestamp</dt> 
<dd>skip conversion if the output file has newer timestamp</dd> 
<dt>-P/--pot</dt> 
<dd>output PO Templates (.pot) rather than PO files (.po)</dd> 
<dt>-l/--language</dt> 
<dd>the target language code</dd> 
<dt>--source-language</dt> 
<dd>the source language code (default 'en')</dd> 
<dt>--keepspaces</dt> 
<dd>Disable automatic stripping of whitespace</dd> 
<dt>--only-aligned</dt> 
<dd>Removes units where sentence number does not correspond</dd>
</dl>
