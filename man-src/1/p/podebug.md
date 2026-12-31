---

title: "podebug(1)"
name: "podebug"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podebug/"
description: "podebug – Insert debug messages into XLIFF and Gettext PO localization files."
---

<p>podebug – Insert debug messages into XLIFF and Gettext PO localization files.</p> <h2>SYNOPSIS</h2>
<pre><code>podebug [--version] [-h|--help] [--manpage] [--progress PROGRESS] [--errorlevel ERRORLEVEL] [-i|--input] INPUT [-x|--exclude EXCLUDE] [-o|--output] OUTPUT [-S|--timestamp] [-f|--format] [--rewrite STYLE] [--ignore APPLICATION] [--preserveplaceholders]</code></pre><h2>DESCRIPTION</h2>
<p>See: http://docs.translatehouse.org/projects/translate-toolkit/en/latest/commands/podebug.html for examples and usage instructions.</p> <h2>OPTIONS</h2>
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
<dd>read from INPUT in po, pot, pot, tmx, xlf, xliff formats</dd> 
<dt>-x/--exclude</dt> 
<dd>exclude names matching EXCLUDE from input paths</dd> 
<dt>-o/--output</dt> 
<dd>write to OUTPUT in po, pot, tmx, xlf, xliff formats</dd> 
<dt>-S/--timestamp</dt> 
<dd>skip conversion if the output file has newer timestamp</dd> 
<dt>-f/--format</dt> 
<dd>specify format string</dd> 
<dt>--rewrite</dt> 
<dd>the translation rewrite style: blank, bracket, chef, classified, en, flipped, unicode, xxx</dd> 
<dt>--ignore</dt> 
<dd>apply tagging ignore rules for the given application: gtk, kde, libreoffice, mozilla, openoffice</dd> 
<dt>--preserveplaceholders</dt> 
<dd>attempt to exclude characters that are part of placeholders when performing character-level rewrites so that consuming applications can still use the placeholders to generate final output</dd>
</dl>
