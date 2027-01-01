---
title: "template2translation(1)"
name: "template2translation"
section: "1"
letter: "t"
url: "/docs/linux/man/1-template2translation/"
description: "template2translation – Convert template files (like .pot or template .xlf files) to translation files, preserving existing translations."
---

<p>template2translation – Convert template files (like .pot or template .xlf files) to translation files, preserving existing translations.</p> <h2>SYNOPSIS</h2>
<pre><code>template2translation [--version] [-h|--help] [--manpage] [--progress PROGRESS] [--errorlevel ERRORLEVEL] [-i|--input] INPUT [-x|--exclude EXCLUDE] [-o|--output] OUTPUT [-t|--template TEMPLATE] [-S|--timestamp] [-P|--pot] [--tm] [-s|--similarity] [--nofuzzymatching]</code></pre><h2>DESCRIPTION</h2>
<p>See: http://docs.translatehouse.org/projects/translate-toolkit/en/latest/commands/pot2po.html for examples and usage instructions.</p> <h2>OPTIONS</h2>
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
<dd>read from INPUT in catkeys, lang, pot, ts, xlf, xliff formats</dd> 
<dt>-x/--exclude</dt> 
<dd>exclude names matching EXCLUDE from input paths</dd> 
<dt>-o/--output</dt> 
<dd>write to OUTPUT in catkeys, lang, po, pot, ts, xlf, xliff formats</dd> 
<dt>-t/--template</dt> 
<dd>read from TEMPLATE in catkeys, lang, po, pot, ts, xlf, xliff formats</dd> 
<dt>-S/--timestamp</dt> 
<dd>skip conversion if the output file has newer timestamp</dd> 
<dt>-P/--pot</dt> 
<dd>output PO Templates (.pot) rather than PO files (.po)</dd> 
<dt>--tm</dt> 
<dd>The file to use as translation memory when fuzzy matching</dd> 
<dt>-s/--similarity</dt> 
<dd>The minimum similarity for inclusion (default: 75%)</dd> 
<dt>--nofuzzymatching</dt> 
<dd>Disable fuzzy matching</dd>
</dl>
