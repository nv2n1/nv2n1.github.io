---
title: "md2po(1)"
name: "md2po"
section: "1"
letter: "m"
url: "/docs/linux/man/1-md2po/"
description: "md2po – Convert Markdown files to Gettext PO localization files."
---

<p>md2po – Convert Markdown files to Gettext PO localization files.</p> <h2>SYNOPSIS</h2>
<pre><code>md2po [--version] [-h|--help] [--manpage] [--progress PROGRESS] [--errorlevel ERRORLEVEL] [-i|--input] INPUT [-x|--exclude EXCLUDE] [-o|--output] OUTPUT [-t|--template TEMPLATE] [-S|--timestamp] [-P|--pot] [--duplicates DUPLICATESTYLE] [--multifile MULTIFILESTYLE] [--no-code-blocks] [--no-frontmatter] [--no-placeholders]</code></pre><h2>DESCRIPTION</h2>
<p>See: http://docs.translatehouse.org/projects/translate-toolkit/en/latest/commands/md2po.html for examples and usage instructions.</p> <h2>OPTIONS</h2>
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
<dd>read from INPUT in markdown, md, text, txt formats</dd> 
<dt>-x/--exclude</dt> 
<dd>exclude names matching EXCLUDE from input paths</dd> 
<dt>-o/--output</dt> 
<dd>write to OUTPUT in po, pot formats</dd> 
<dt>-t/--template</dt> 
<dd>read from TEMPLATE in</dd> 
<dt>-S/--timestamp</dt> 
<dd>skip conversion if the output file has newer timestamp</dd> 
<dt>-P/--pot</dt> 
<dd>output PO Templates (.pot) rather than PO files (.po)</dd> 
<dt>--duplicates</dt> 
<dd>what to do with duplicate strings (identical source text): merge, msgctxt (default: 'msgctxt')</dd> 
<dt>--multifile</dt> 
<dd>how to split po/pot files (single, toplevel or onefile)</dd> 
<dt>--no-code-blocks</dt> 
<dd>do not extract code blocks for translation</dd> 
<dt>--no-frontmatter</dt> 
<dd>do not extract front matter for translation</dd> 
<dt>--no-placeholders</dt> 
<dd>render inline elements (links, images, autolinks, HTML spans) verbatim in translation units instead of replacing them with {n} placeholder markers</dd>
</dl>
