---
title: "yodlpost(1)"
name: "yodlpost"
section: "1"
letter: "y"
url: "/docs/linux/man/1-yodlpost/"
description: "yodlpost – Yodl post-processor"
---

<p>yodlpost – Yodl post-processor</p> <h2>SYNOPSIS</h2>
<pre><code>yodlpost [options] index yodlout [out]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>Yodl</b> post processor is used to solve references into the converted text, and to split (where appropriate) the converted <b>Yodl</b> text in parts. Some conversions do not require post-processing, such as LaTeX, but most do. Therefore, in most cases a <b>Yodl</b> conversion consists of two phases:</p>
<dl> 
<dt>o</dt> 
<dd>First, <b>yodl</b>(1) is called, producing a raw output file and an associated <i>index</i> file;</dd> 
<dt>o</dt> 
<dd>Then, <b>yodlpost</b>(1) is called, converting these two files into a final document. Normally, <b>yodl2...</b>(1) scripts are used to perform complete <b>Yodl</b> conversions.</dd>
</dl> <h2>OPTIONS</h2>
<p><b>-x ext</b>: extension of the <i>out</i>-<b>s</b> if different from <i>out</i>’s extension itself. If omitted, and <i>out</i> has no extension, <i>ypp</i> (Yodl Post Processor) is used.</p> <h2>SEE ALSO</h2>
<p><b>yodl</b>(1), <b>yodlbuiltins</b>(7), <b>yodlconverters</b>(1), <b>yodlletter</b>(7), <b>yodlmacros</b>(7), <b>yodlmanpage</b>(7), <b>yodlstriproff</b>(1), <b>yodltables</b>(7), <b>yodlverbinsert</b>(1).</p> <h2>BUGS</h2>
<p>-</p> <h2>AUTHOR</h2>
<p>Frank B. Brokken (f.b.brokken@rug.nl),</p>
