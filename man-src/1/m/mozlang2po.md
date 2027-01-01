---
title: "mozlang2po(1)"
name: "mozlang2po"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mozlang2po/"
description: "mozlang2po – Convert Mozilla .lang files to Gettext PO localization files."
---

<p>mozlang2po – Convert Mozilla .lang files to Gettext PO localization files.</p> <h2>SYNOPSIS</h2>
<pre><code>mozlang2po [--version] [-h|--help] [--manpage] [--progress PROGRESS] [--errorlevel ERRORLEVEL] [-i|--input] INPUT [-x|--exclude EXCLUDE] [-o|--output] OUTPUT [-S|--timestamp] [-P|--pot] [--encoding] [--duplicates DUPLICATESTYLE]</code></pre><h2>OPTIONS</h2>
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
<dd>read from INPUT in lang format</dd> 
<dt>-x/--exclude</dt> 
<dd>exclude names matching EXCLUDE from input paths</dd> 
<dt>-o/--output</dt> 
<dd>write to OUTPUT in po, pot formats</dd> 
<dt>-S/--timestamp</dt> 
<dd>skip conversion if the output file has newer timestamp</dd> 
<dt>-P/--pot</dt> 
<dd>output PO Templates (.pot) rather than PO files (.po)</dd> 
<dt>--encoding</dt> 
<dd>The encoding of the input file (default: UTF-8)</dd> 
<dt>--duplicates</dt> 
<dd>what to do with duplicate strings (identical source text): merge, msgctxt (default: 'msgctxt')</dd>
</dl>
