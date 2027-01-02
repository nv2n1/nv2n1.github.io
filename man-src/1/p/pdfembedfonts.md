---
title: "pdfembedfonts(1)"
name: "pdfembedfonts"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pdfembedfonts/"
description: "pdfembedfonts – PDF Metadata Updater"
---

<p><code>pdfembedfonts</code> – PDF Metadata Updater</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>pdfembedfonts</code></td> <td>[Input PDF] [Output PDF] <code>-optimize</code></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>pdfembedfonts</code> uses GhostScript to make a copy of a given PDF file which included all required font data. Optionally, the resulting PDF will also be optimized (&quot;fast web view&quot;, &quot;linearized&quot;).</p> <h2>ARGUMENTS</h2>
<p>The following arguments have to be provided:</p>
<dl> 
<dt>Input PDF</dt> 
<dd>The input PDF file name.</dd> 
<dt>Output PDF</dt> 
<dd>The output PDF file name.</dd> 
<dt><code>-optimize</code></dt> 
<dd>Optimize the resulting PDF file for fast web view.</dd>
</dl> <h2>EXAMPLES</h2>
<p>A pdfembedfonts usage example:</p>
<dl> 
<dt>pdfembedfonts MyDocument.pdf MyDocument-with-Embedded-Fonts.pdf</dt> <dd style="width: auto;"> </dd>
</dl> <h2>AUTHORS</h2>
<p>Thomas Dreibholz <br/> https://www.nntb.no/~dreibh/netperfmeter <br/> mailto://thomas.dreibholz@gmail.com</p>
