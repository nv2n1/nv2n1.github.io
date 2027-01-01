---
title: "android2po(1)"
name: "android2po"
section: "1"
letter: "a"
url: "/docs/linux/man/1-android2po/"
description: "android2po – Convert Android string files to Gettext PO localization files."
---

<p>android2po – Convert Android string files to Gettext PO localization files.</p> <h2>SYNOPSIS</h2>
<pre><code>android2po [--version] [-h|--help] [--manpage] [--progress PROGRESS] [--errorlevel ERRORLEVEL] [-i|--input] INPUT [-x|--exclude EXCLUDE] [-o|--output] OUTPUT [-t|--template TEMPLATE] [-S|--timestamp] [--duplicates DUPLICATESTYLE]</code></pre><h2>DESCRIPTION</h2>
<p>See: http://docs.translatehouse.org/projects/translate-toolkit/en/latest/commands/android2po.html for examples and usage instructions.</p> <h2>OPTIONS</h2>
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
<dd>read from INPUT in xml format</dd> 
<dt>-x/--exclude</dt> 
<dd>exclude names matching EXCLUDE from input paths</dd> 
<dt>-o/--output</dt> 
<dd>write to OUTPUT in po, pot formats</dd> 
<dt>-t/--template</dt> 
<dd>read from TEMPLATE in xml format</dd> 
<dt>-S/--timestamp</dt> 
<dd>skip conversion if the output file has newer timestamp</dd> 
<dt>--duplicates</dt> 
<dd>what to do with duplicate strings (identical source text): merge, msgctxt (default: 'msgctxt')</dd>
</dl>
