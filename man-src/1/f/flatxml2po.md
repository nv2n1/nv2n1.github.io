---
title: "flatxml2po(1)"
name: "flatxml2po"
section: "1"
letter: "f"
url: "/docs/linux/man/1-flatxml2po/"
description: "flatxml2po – Convert flat XML files to Gettext PO localization files."
---

<p>flatxml2po – Convert flat XML files to Gettext PO localization files.</p> <h2>SYNOPSIS</h2>
<pre><code>flatxml2po [--version] [-h|--help] [--manpage] [--progress PROGRESS] [--errorlevel ERRORLEVEL] [-i|--input] INPUT [-x|--exclude EXCLUDE] [-o|--output] OUTPUT [-S|--timestamp] [-r|--root] [-v|--value] [-k|--key] [-n|--namespace]</code></pre><h2>DESCRIPTION</h2>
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
<dd>read from INPUT in xml format</dd> 
<dt>-x/--exclude</dt> 
<dd>exclude names matching EXCLUDE from input paths</dd> 
<dt>-o/--output</dt> 
<dd>write to OUTPUT in po, pot formats</dd> 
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
</dl>
