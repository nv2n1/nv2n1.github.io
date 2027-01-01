---
title: "yaml2po(1)"
name: "yaml2po"
section: "1"
letter: "y"
url: "/docs/linux/man/1-yaml2po/"
description: "yaml2po – Convert YAML files to Gettext PO localization files."
---

<p>yaml2po – Convert YAML files to Gettext PO localization files.</p> <h2>SYNOPSIS</h2>
<pre><code>yaml2po [--version] [-h|--help] [--manpage] [--progress PROGRESS] [--errorlevel ERRORLEVEL] [-i|--input] INPUT [-x|--exclude EXCLUDE] [-o|--output] OUTPUT [-t|--template TEMPLATE] [-S|--timestamp] [-P|--pot] [--duplicates DUPLICATESTYLE] [--personality TYPE]</code></pre><h2>DESCRIPTION</h2>
<p>See: http://docs.translatehouse.org/projects/translate-toolkit/en/latest/commands/yaml2po.html for examples and usage instructions.</p> <h2>OPTIONS</h2>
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
<dd>read from INPUT in yaml, yml formats</dd> 
<dt>-x/--exclude</dt> 
<dd>exclude names matching EXCLUDE from input paths</dd> 
<dt>-o/--output</dt> 
<dd>write to OUTPUT in po, pot formats</dd> 
<dt>-t/--template</dt> 
<dd>read from TEMPLATE in yaml, yml formats</dd> 
<dt>-S/--timestamp</dt> 
<dd>skip conversion if the output file has newer timestamp</dd> 
<dt>-P/--pot</dt> 
<dd>output PO Templates (.pot) rather than PO files (.po)</dd> 
<dt>--duplicates</dt> 
<dd>what to do with duplicate strings (identical source text): merge, msgctxt (default: 'msgctxt')</dd> 
<dt>--personality</dt> 
<dd>override the input YAML format: default, ruby (for Ruby on Rails YAML files with a language root node, e.g. 'en:' or 'ca:')</dd>
</dl>
