---
title: "cg-conv(1)"
name: "cg-conv"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cg-conv/"
description: "cg-conv – This application is part of ( cg3 )"
---

<p>cg-conv – This application is part of ( <b>cg3</b> )</p>
<p>This tool is part of the CG-3 constraint grammar system: <b>https://edu.visl.dk/cg3.html</b>.</p> <h2>SYNOPSIS</h2>
<pre><code>cg-conv [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p><b>cg-conv</b> is the program used to convert a text stream between various formats. By default it tries to auto-detect the input format and convert that to the CG-3 stream format. It will read from stdin and output to stdout.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>shows this help</dd> 
<dt>-?, <b>--</b>?</dt> 
<dd>shows this help</dd> 
<dt><b>-p</b>, <b>--prefix</b></dt> 
<dd>sets the mapping prefix; defaults to @</dd> 
<dt><b>-u</b>, <b>--in-auto</b></dt> 
<dd>auto-detect input format (default)</dd> 
<dt><b>-c</b>, <b>--in-cg</b></dt> 
<dd>sets input format to CG</dd> 
<dt><b>-n</b>, <b>--in-niceline</b></dt> 
<dd>sets input format to Niceline CG</dd> 
<dt><b>-a</b>, <b>--in-apertium</b></dt> 
<dd>sets input format to Apertium</dd> 
<dt><b>-f</b>, <b>--in-fst</b></dt> 
<dd>sets input format to HFST/XFST</dd> 
<dt><b>-p</b>, <b>--in-plain</b></dt> 
<dd>sets input format to plain text</dd> 
<dt><b>-C</b>, <b>--out-cg</b></dt> 
<dd>sets output format to CG (default)</dd> 
<dt><b>-A</b>, <b>--out-apertium</b></dt> 
<dd>sets output format to Apertium</dd> 
<dt><b>-N</b>, <b>--out-niceline</b></dt> 
<dd>sets output format to Niceline CG</dd> 
<dt><b>-P</b>, <b>--out-plain</b></dt> 
<dd>sets output format to plain text</dd> 
<dt><b>-r</b>, <b>--rtl</b></dt> 
<dd>sets sub-reading direction to RTL (default)</dd> 
<dt><b>-l</b>, <b>--ltr</b></dt> 
<dd>sets sub-reading direction to LTR</dd>
</dl>
 <h2>SEE ALSO</h2>
<p><i>vislcg3(1),</i> https://edu.visl.dk/cg3/chunked/streamformats.html</p> <h2>BUGS</h2>
<p>Email to: Tino Didriksen &lt;mail@tinodidriksen.com&gt;</p> <h2>AUTHOR</h2>
<p>(c) 2010-2014 GrammarSoft ApS</p>
