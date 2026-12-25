---
title: "update-language-def(8)"
name: "update-language-def"
section: "8"
letter: "u"
url: "/docs/linux/man/8-update-language-def/"
description: "update-language – generate hyphenation configuration for TeX engines"
---

<p>update-language – generate hyphenation configuration for TeX engines</p> <h2>SYNOPSIS</h2>
<pre><code>update-language(-dat,-def,-lua) [OPTIONS ...]</code></pre><h2>DESCRIPTION</h2>
<p>Generate hyphenation configuration files language.dat, .def, .dat.lua</p>
<p>When called as update-language, all three configurations files are generated. Otherwise only the selected one.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b>, <b>--conf-file</b>=<i>FILE</i></dt> 
<dd>file giving additional hyphen specifications</dd>
</dl>
<p><b>-o</b>, <b>--output-file</b>=<i>FILE</i> file to write the output to</p>
<dl> 
<dt><b>-d</b>, <b>--output-dir</b>=<i>DIR</i></dt> 
<dd>directory where files are written</dd> 
<dt><b>--checks</b></dt> 
<dd>perform sanity checks on the generated config file</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>don't write anything to the standard output during normal operation</dd> 
<dt><b>-h</b>, -?, <b>--help</b></dt> 
<dd>display this help message and exit</dd> 
<dt><b>--version</b></dt> 
<dd>output version information and exit</dd>
</dl> <h2>FILES</h2>
<p>The default output directory is</p>
<dl> 
 
<dd><i>/var/lib/texmf/tex/generic/config</i></dd>
</dl>
<p>The default output files are</p>
<dl> 
<dt>for update-language-dat</dt> 
<dd>language.dat</dd> 
<dt>for update-language-def</dt> 
<dd>language.def</dd> 
<dt>for update-language-lua</dt> 
<dd>language.dat.lua</dd>
</dl>
<p>If <b>-o</b>/--output-file is given, it overrides all defaults.</p>
