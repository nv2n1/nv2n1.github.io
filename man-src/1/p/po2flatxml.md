---
title: "po2flatxml(1)"
name: "po2flatxml"
section: "1"
letter: "p"
url: "/docs/linux/man/1-po2flatxml/"
description: "po2flatxml – Convert Gettext PO localization files to flat XML files."
---

<p>po2flatxml – Convert Gettext PO localization files to flat XML files.</p> <h2>SYNOPSIS</h2>
<pre><code>po2flatxml [--version] [-h|--help] [--manpage] [--progress PROGRESS] [--errorlevel ERRORLEVEL] [-i|--input] INPUT [-x|--exclude EXCLUDE] [-o|--output] OUTPUT [-t|--template TEMPLATE] [-S|--timestamp] [-r|--root] [-v|--value] [-k|--key] [-n|--namespace] [-w|--indent]</code></pre><h2>DESCRIPTION</h2>
<p>See: http://docs.translatehouse.org/projects/translate-toolkit/en/latest/commands/flatxml2po.html for examples and usage instructions.</p> <h2>OPTIONS</h2>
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
<dd>write to OUTPUT in xml format</dd> 
<dt>-t/--template</dt> 
<dd>read from TEMPLATE in xml format</dd> 
<dt>-S/--timestamp</dt> 
<dd>skip conversion if the output file has newer timestamp</dd> 
<dt>-r/--root</dt> 
<dd>name of the XML root element (default: &quot;root&quot;)</dd> 
<dt>-v/--value</dt> 
<dd>name of the XML value element (default: &quot;str&quot;)</dd> 
<dt>-k/--key</dt> 
<dd>name of the XML key attribute (default: &quot;key&quot;)</dd> 
<dt>-n/--namespace</dt> 
<dd>XML namespace uri (default: None)</dd> 
<dt>-w/--indent</dt> 
<dd>indent width in spaces, 0 for no indent (default: 2)</dd>
</dl>
