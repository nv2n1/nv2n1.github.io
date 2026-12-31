---

title: "po2csv(1)"
name: "po2csv"
section: "1"
letter: "p"
url: "/docs/linux/man/1-po2csv/"
description: "po2csv – Convert Gettext PO localization files to Comma-Separated Value (.csv) files."
---

<p>po2csv – Convert Gettext PO localization files to Comma-Separated Value (.csv) files.</p> <h2>SYNOPSIS</h2>
<pre><code>po2csv [--version] [-h|--help] [--manpage] [--progress PROGRESS] [--errorlevel ERRORLEVEL] [-i|--input] INPUT [-x|--exclude EXCLUDE] [-o|--output] OUTPUT [-S|--timestamp] [--columnorder]</code></pre><h2>DESCRIPTION</h2>
<p>See: http://docs.translatehouse.org/projects/translate-toolkit/en/latest/commands/csv2po.html for examples and usage instructions.</p> <h2>OPTIONS</h2>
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
<dd>write to OUTPUT in csv format</dd> 
<dt>-S/--timestamp</dt> 
<dd>skip conversion if the output file has newer timestamp</dd> 
<dt>--columnorder</dt> 
<dd>specify the order and position of columns (location,source,target,context)</dd>
</dl>
