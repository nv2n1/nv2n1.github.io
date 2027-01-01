---
title: "filetypes.conf(5)"
name: "filetypes-conf"
section: "5"
letter: "f"
url: "/docs/linux/man/5-filetypes-conf/"
description: "filetypes.conf – the file type configuration of highlight"
---

<p>filetypes.conf – the file type configuration of highlight</p>
 <h2>DESCRIPTION</h2>
<p>This config file contains filename extensions and shebang patterns which are mapped to highlight's syntax definitions.</p>
<p>If there is only one extension, just name the lang file accordingly and it will work (no entry needed in this file).</p>
<p>The filetype entries in gui_files/ext/fileopenfilter.conf should also be updated.</p>
<p>Extensions can be configured for multiple languages (see &quot;asm&quot;, which is assigned to assembler and fasm).</p>
<p>The command line (CLI) and Qt GUI builds handle ambiguous assignments as follows:</p>
<p>- CLI: the first association listed here will be used</p>
<p>- GUI: a syntax selection prompt will be shown</p>
<p>If a filename has no extension by convention (ie. makefile), it may be added here nevertheless or be configured as &quot;Shebang&quot;.</p>
<p>Location: The first filetypes.conf found in a highlight search directory wins.</p>
<p>It's easily possible to enhance highlight's database of programming languages and colour themes. See the README file for details.</p> <h2>EXTENSION MAPPING EXAMPLE</h2>
<dl> 
<dt>{ Lang='purebasic', Extensions={'pb', 'pbi'} }</dt> 

</dl> <h2>SHEBANG MAPPING EXAMPLE</h2>
<dl> 
<dt>{ Lang='xml', Shebang=[[^\s*&lt;\?xml\s+version='1.0'\s+[^(\?&gt;)]*?&gt;\s*$]] }</dt> 

</dl> <h2>AUTHORS</h2>
<p>Andre Simon &lt;as@andre-simon.de&gt;</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-highlight/">highlight</a>(1) man page</p>
