---
title: "y2racc(1)"
name: "y2racc"
section: "1"
letter: "y"
url: "/docs/linux/man/1-y2racc/"
description: "y2racc – Yacc grammar to racc grammar"
---

<p>y2racc – Yacc grammar to racc grammar</p> <h2>SYNOPSIS</h2>
<pre><code>y2racc [options] raccfile</code></pre><h2>DESCRIPTION</h2>
<p>Y2racc converts yacc grammar to racc grammar.</p> <h2>OPTIONS</h2>
<dl> 
<dt> <br/> <b>-o, --output-file &lt;outfile&gt;</b></dt> 
<dd>name of output file. [r.&lt;inputfile&gt;]</dd> 
<dt> <br/> <b>-c &lt;name&gt;</b></dt> 
<dd>name of parser class. [MyParser]</dd> 
<dt> <br/> <b>-u</b></dt> 
<dd>output also user code (%%....)</dd> 
<dt> <br/> <b>-H</b></dt> 
<dd>cut off header (%{....%})</dd> 
<dt> <br/> <b>-A</b></dt> 
<dd>cut off actions.</dd> 
<dt> <br/> <b>-U</b></dt> 
<dd>cut off user code (%%....) (default)</dd> 
<dt> <br/> <b>-h, --help</b></dt> 
<dd>print this message and quit.</dd> 
<dt> <br/> <b>--version</b></dt> 
<dd>print version and quit.</dd> 
<dt> <br/> <b>--copyright</b></dt> 
<dd>print copyright and quit.</dd>
</dl> <h2>SEE ALSO</h2>
<p>/usr/share/doc/racc/html.en/index.html (English) or /usr/share/doc/racc/html.ja/index.html (Japanese).</p>
