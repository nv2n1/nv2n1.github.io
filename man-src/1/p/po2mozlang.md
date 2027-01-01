---
title: "po2mozlang(1)"
name: "po2mozlang"
section: "1"
letter: "p"
url: "/docs/linux/man/1-po2mozlang/"
description: "po2mozlang – Convert Gettext PO localization files to Mozilla .lang files."
---

<p>po2mozlang – Convert Gettext PO localization files to Mozilla .lang files.</p> <h2>SYNOPSIS</h2>
<pre><code>po2mozlang [--version] [-h|--help] [--manpage] [--progress PROGRESS] [--errorlevel ERRORLEVEL] [-i|--input] INPUT [-x|--exclude EXCLUDE] [-o|--output] OUTPUT [-t|--template TEMPLATE] [-S|--timestamp] [--mark-active] [--threshold PERCENT] [--fuzzy] [--nofuzzy]</code></pre><h2>OPTIONS</h2>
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
<dd>write to OUTPUT in lang format</dd> 
<dt>-t/--template</dt> 
<dd>read from TEMPLATE in lang format</dd> 
<dt>-S/--timestamp</dt> 
<dd>skip conversion if the output file has newer timestamp</dd> 
<dt>--mark-active</dt> 
<dd>mark the file as active</dd> 
<dt>--threshold</dt> 
<dd>only convert files where the translation completion is above PERCENT</dd> 
<dt>--fuzzy</dt> 
<dd>use translations marked fuzzy</dd> 
<dt>--nofuzzy</dt> 
<dd>don't use translations marked fuzzy (default)</dd>
</dl>
