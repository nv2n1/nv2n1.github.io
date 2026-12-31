---

title: "po2txt(1)"
name: "po2txt"
section: "1"
letter: "p"
url: "/docs/linux/man/1-po2txt/"
description: "po2txt – Convert Gettext PO localization files to plain text (.txt) files."
---

<p>po2txt – Convert Gettext PO localization files to plain text (.txt) files.</p> <h2>SYNOPSIS</h2>
<pre><code>po2txt [--version] [-h|--help] [--manpage] [--progress PROGRESS] [--errorlevel ERRORLEVEL] [-i|--input] INPUT [-x|--exclude EXCLUDE] [-o|--output] OUTPUT [-t|--template TEMPLATE] [-S|--timestamp] [--encoding] [-w|--wrap WRAP] [--flavour FLAVOUR] [--no-segmentation] [--threshold PERCENT] [--fuzzy] [--nofuzzy]</code></pre><h2>DESCRIPTION</h2>
<p>See: http://docs.translatehouse.org/projects/translate-toolkit/en/latest/commands/txt2po.html for examples and usage instructions.</p> <h2>OPTIONS</h2>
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
<dd>read from INPUT in po, pot, xlf, xliff formats</dd> 
<dt>-x/--exclude</dt> 
<dd>exclude names matching EXCLUDE from input paths</dd> 
<dt>-o/--output</dt> 
<dd>write to OUTPUT in txt format</dd> 
<dt>-t/--template</dt> 
<dd>read from TEMPLATE in txt format</dd> 
<dt>-S/--timestamp</dt> 
<dd>skip conversion if the output file has newer timestamp</dd> 
<dt>--encoding</dt> 
<dd>The encoding of the template file (default: UTF-8)</dd> 
<dt>-w/--wrap</dt> 
<dd>set number of columns to wrap text at</dd> 
<dt>--flavour</dt> 
<dd>The flavour of text file: plain (default), dokuwiki, mediawiki</dd> 
<dt>--no-segmentation</dt> 
<dd>Don't segment the file, treat it like a single message</dd> 
<dt>--threshold</dt> 
<dd>only convert files where the translation completion is above PERCENT</dd> 
<dt>--fuzzy</dt> 
<dd>use translations marked fuzzy</dd> 
<dt>--nofuzzy</dt> 
<dd>don't use translations marked fuzzy (default)</dd>
</dl>
