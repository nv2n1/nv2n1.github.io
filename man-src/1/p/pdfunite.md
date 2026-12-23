---

title: "pdfunite(1)"
name: "pdfunite"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pdfunite/"
description: "pdfunite – Portable Document Format (PDF) page merger"
---

<p>pdfunite – Portable Document Format (PDF) page merger</p> <h2>SYNOPSIS</h2>
<pre><code>pdfunite [options] PDF-sourcefile1..PDF-sourcefilen
    PDF-destfile</code></pre><h2>DESCRIPTION</h2>
<p><b>pdfunite</b> merges several PDF (Portable Document Format) files in order of their occurrence on command line to one PDF result file.</p>
<dl> 
<dt>Neither of the PDF-sourcefile1 to PDF-sourcefilen should be encrypted.</dt> 

</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-v</b></dt> 
<dd>Print copyright and version information.</dd> 
<dt><b>-h</b></dt> 
<dd>Print usage information. (<b>-help</b> and <b>--help</b> are equivalent.)</dd>
</dl> <h2>EXAMPLE</h2>
<p>pdfunite sample1.pdf sample2.pdf sample.pdf</p>
<dl> 
<dt>merges all pages from sample1.pdf and sample2.pdf (in that order) and creates sample.pdf</dt> 

</dl> <h2>AUTHOR</h2>
<p>The pdfunite software and documentation are copyright 1996-2004 Glyph &amp; Cog, LLC and copyright 2005-2011 The Poppler Developers - http://poppler.freedesktop.org</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pdfdetach/">pdfdetach</a></b>(1), <b><a href="/docs/linux/man/1-pdffonts/">pdffonts</a></b>(1), <b><a href="/docs/linux/man/1-pdfimages/">pdfimages</a></b>(1), <b><a href="/docs/linux/man/1-pdfinfo/">pdfinfo</a></b>(1), <b><a href="/docs/linux/man/1-pdftocairo/">pdftocairo</a></b>(1), <b><a href="/docs/linux/man/1-pdftohtml/">pdftohtml</a></b>(1), <b><a href="/docs/linux/man/1-pdftoppm/">pdftoppm</a></b>(1), <b><a href="/docs/linux/man/1-pdftops/">pdftops</a></b>(1), <b><a href="/docs/linux/man/1-pdftotext/">pdftotext</a></b>(1) <b><a href="/docs/linux/man/1-pdfseparate/">pdfseparate</a></b>(1), <b><a href="/docs/linux/man/1-pdfsig/">pdfsig</a></b>(1)</p>
