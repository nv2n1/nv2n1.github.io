---

title: "po2tmx(1)"
name: "po2tmx"
section: "1"
letter: "p"
url: "/docs/linux/man/1-po2tmx/"
description: "po2tmx – Convert Gettext PO localization files to a TMX (Translation Memory eXchange) file."
---

<p>po2tmx – Convert Gettext PO localization files to a TMX (Translation Memory eXchange) file.</p> <h2>SYNOPSIS</h2>
<pre><code>po2tmx [--version] [-h|--help] [--manpage] [--progress PROGRESS] [--errorlevel ERRORLEVEL] [-i|--input] INPUT [-x|--exclude EXCLUDE] [-o|--output] OUTPUT [-S|--timestamp] [-l|--language LANG] [--source-language LANG] [--comments]</code></pre><h2>DESCRIPTION</h2>
<p>See: http://docs.translatehouse.org/projects/translate-toolkit/en/latest/commands/po2tmx.html for examples and usage instructions.</p> <h2>OPTIONS</h2>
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
<dd>read from INPUT in po, pot formats</dd> 
<dt>-x/--exclude</dt> 
<dd>exclude names matching EXCLUDE from input paths</dd> 
<dt>-o/--output</dt> 
<dd>write to OUTPUT in tmx format</dd> 
<dt>-S/--timestamp</dt> 
<dd>skip conversion if the output file has newer timestamp</dd> 
<dt>-l/--language</dt> 
<dd>set target language code (e.g. af-ZA) [required]</dd> 
<dt>--source-language</dt> 
<dd>set source language code (default: en)</dd> 
<dt>--comments</dt> 
<dd>set default comment import: none, source, type or others (default: none)</dd>
</dl>
