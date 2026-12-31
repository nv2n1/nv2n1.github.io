---

title: "porestructure(1)"
name: "porestructure"
section: "1"
letter: "p"
url: "/docs/linux/man/1-porestructure/"
description: "porestructure – Restructure Gettxt PO files produced by :doc:`poconflicts </commands/poconflicts>` into the original directory tree for merging using :doc:`pomerge </commands/pomerge>`."
---

<p>porestructure – Restructure Gettxt PO files produced by :doc:`poconflicts &lt;/commands/poconflicts&gt;` into the original directory tree for merging using :doc:`pomerge &lt;/commands/pomerge&gt;`.</p> <h2>SYNOPSIS</h2>
<pre><code>porestructure [--version] [-h|--help] [--manpage] [--progress PROGRESS] [--errorlevel ERRORLEVEL] [-i|--input] INPUT [-x|--exclude EXCLUDE] [-o|--output] OUTPUT</code></pre><h2>DESCRIPTION</h2>
<p>See: http://docs.translatehouse.org/projects/translate-toolkit/en/latest/commands/pomerge.html for examples and usage instructions.</p> <h2>OPTIONS</h2>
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
<dd>read from INPUT in po format</dd> 
<dt>-x/--exclude</dt> 
<dd>exclude names matching EXCLUDE from input paths</dd> 
<dt>-o/--output</dt> 
<dd>write to OUTPUT in po format</dd>
</dl>
