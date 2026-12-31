---

title: "po2rc(1)"
name: "po2rc"
section: "1"
letter: "p"
url: "/docs/linux/man/1-po2rc/"
description: "po2rc – Convert Gettext PO localization files back to Windows Resource (.rc) files."
---

<p>po2rc – Convert Gettext PO localization files back to Windows Resource (.rc) files.</p> <h2>SYNOPSIS</h2>
<pre><code>po2rc [--version] [-h|--help] [--manpage] [--progress PROGRESS] [--errorlevel ERRORLEVEL] [-i|--input] INPUT [-x|--exclude EXCLUDE] [-o|--output] OUTPUT [-t|--template TEMPLATE] [-S|--timestamp] [--charset CHARSET] [--charset-output CHARSET] [-l|--lang LANG] [--sublang SUBLANG] [--threshold PERCENT] [--fuzzy] [--nofuzzy]</code></pre><h2>DESCRIPTION</h2>
<p>See: http://docs.translatehouse.org/projects/translate-toolkit/en/latest/commands/rc2po.html for examples and usage instructions.</p> <h2>OPTIONS</h2>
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
<dd>write to OUTPUT in rc format</dd> 
<dt>-t/--template</dt> 
<dd>read from TEMPLATE in rc format</dd> 
<dt>-S/--timestamp</dt> 
<dd>skip conversion if the output file has newer timestamp</dd> 
<dt>--charset</dt> 
<dd>charset to use to decode the template RC files (default: utf-8)</dd> 
<dt>--charset-output</dt> 
<dd>charset to use to encode the RC file (default: auto)</dd> 
<dt>-l/--lang</dt> 
<dd>LANG entry</dd> 
<dt>--sublang</dt> 
<dd>SUBLANG entry (default: SUBLANG_DEFAULT)</dd> 
<dt>--threshold</dt> 
<dd>only convert files where the translation completion is above PERCENT</dd> 
<dt>--fuzzy</dt> 
<dd>use translations marked fuzzy</dd> 
<dt>--nofuzzy</dt> 
<dd>don't use translations marked fuzzy (default)</dd>
</dl>
