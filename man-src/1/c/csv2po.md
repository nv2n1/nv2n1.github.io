---

title: "csv2po(1)"
name: "csv2po"
section: "1"
letter: "c"
url: "/docs/linux/man/1-csv2po/"
description: "csv2po – Convert Comma-Separated Value (.csv) files to Gettext PO localization files."
---

<p>csv2po – Convert Comma-Separated Value (.csv) files to Gettext PO localization files.</p> <h2>SYNOPSIS</h2>
<pre><code>csv2po [--version] [-h|--help] [--manpage] [--progress PROGRESS] [--errorlevel ERRORLEVEL] [-i|--input] INPUT [-x|--exclude EXCLUDE] [-o|--output] OUTPUT [-t|--template TEMPLATE] [-S|--timestamp] [-P|--pot] [--charset CHARSET] [--columnorder] [--duplicates DUPLICATESTYLE]</code></pre><h2>DESCRIPTION</h2>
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
<dd>read from INPUT in csv format</dd> 
<dt>-x/--exclude</dt> 
<dd>exclude names matching EXCLUDE from input paths</dd> 
<dt>-o/--output</dt> 
<dd>write to OUTPUT in po, pot formats</dd> 
<dt>-t/--template</dt> 
<dd>read from TEMPLATE in po, pot, pot formats</dd> 
<dt>-S/--timestamp</dt> 
<dd>skip conversion if the output file has newer timestamp</dd> 
<dt>-P/--pot</dt> 
<dd>output PO Templates (.pot) rather than PO files (.po)</dd> 
<dt>--charset</dt> 
<dd>set charset to decode from csv files</dd> 
<dt>--columnorder</dt> 
<dd>specify the order and position of columns (location,source,target,context)</dd> 
<dt>--duplicates</dt> 
<dd>what to do with duplicate strings (identical source text): merge, msgctxt (default: 'msgctxt')</dd>
</dl>
