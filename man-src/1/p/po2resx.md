---
title: "po2resx(1)"
name: "po2resx"
section: "1"
letter: "p"
url: "/docs/linux/man/1-po2resx/"
description: "po2resx – Convert Gettext PO localisation files to .Net Resource (.resx) files."
---

<p>po2resx – Convert Gettext PO localisation files to .Net Resource (.resx) files.</p> <h2>SYNOPSIS</h2>
<pre><code>po2resx [--version] [-h|--help] [--manpage] [--progress PROGRESS] [--errorlevel ERRORLEVEL] [-i|--input] INPUT [-x|--exclude EXCLUDE] [-o|--output] OUTPUT [-t|--template TEMPLATE] [-S|--timestamp] [--fuzzy] [--nofuzzy]</code></pre><h2>DESCRIPTION</h2>
<p>See: http://docs.translatehouse.org/projects/translate-toolkit/en/latest/commands/resx2po.html for examples and usage instructions.</p> <h2>OPTIONS</h2>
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
<dd>write to OUTPUT in resx format</dd> 
<dt>-t/--template</dt> 
<dd>read from TEMPLATE in resx format</dd> 
<dt>-S/--timestamp</dt> 
<dd>skip conversion if the output file has newer timestamp</dd> 
<dt>--fuzzy</dt> 
<dd>use translations marked fuzzy</dd> 
<dt>--nofuzzy</dt> 
<dd>don't use translations marked fuzzy (default)</dd>
</dl>
