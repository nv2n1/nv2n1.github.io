---

title: "pdfseparate(1)"
name: "pdfseparate"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pdfseparate/"
description: "pdfseparate – Portable Document Format (PDF) page extractor"
---

<p>pdfseparate – Portable Document Format (PDF) page extractor</p> <h2>SYNOPSIS</h2>
<pre><code>pdfseparate [options] PDF-file PDF-page-pattern</code></pre><h2>DESCRIPTION</h2>
<p><b>pdfseparate</b> extract single pages from a Portable Document Format (PDF).</p>
<p>pdfseparate reads the PDF file <i>PDF-file</i>, extracts one or more pages, and writes one PDF file for each page to <i>PDF-page-pattern.</i></p>
<p>PDF-page-pattern should contain <b>%d</b> (or any variant respecting printf format), since %d is replaced by the page number.</p>
<dl> 
<dt>The PDF-file should not be encrypted.</dt> 

</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-f</b><i> number</i></dt> 
<dd>Specifies the first page to extract. If -f is omitted, extraction starts with page 1.</dd> 
<dt><b>-l</b><i> number</i></dt> 
<dd>Specifies the last page to extract. If -l is omitted, extraction ends with the last page.</dd> 
<dt><b>-v</b></dt> 
<dd>Print copyright and version information.</dd> 
<dt><b>-h</b></dt> 
<dd>Print usage information. (<b>-help</b> and <b>--help</b> are equivalent.)</dd>
</dl> <h2>EXAMPLE</h2>
<p>pdfseparate sample.pdf sample-%d.pdf</p>
<dl> 
<dt>extracts all pages from sample.pdf, if i.e. sample.pdf has 3 pages, it produces</dt> 
 
<dt>sample-1.pdf, sample-2.pdf, sample-3.pdf</dt> 

</dl> <h2>AUTHOR</h2>
<p>The pdfseparate software and documentation are copyright 1996-2004 Glyph &amp; Cog, LLC and copyright 2005-2011 The Poppler Developers - http://poppler.freedesktop.org</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pdfdetach/">pdfdetach</a></b>(1), <b><a href="/docs/linux/man/1-pdffonts/">pdffonts</a></b>(1), <b><a href="/docs/linux/man/1-pdfimages/">pdfimages</a></b>(1), <b><a href="/docs/linux/man/1-pdfinfo/">pdfinfo</a></b>(1), <b><a href="/docs/linux/man/1-pdftocairo/">pdftocairo</a></b>(1), <b><a href="/docs/linux/man/1-pdftohtml/">pdftohtml</a></b>(1), <b><a href="/docs/linux/man/1-pdftoppm/">pdftoppm</a></b>(1), <b><a href="/docs/linux/man/1-pdftops/">pdftops</a></b>(1), <b><a href="/docs/linux/man/1-pdftotext/">pdftotext</a></b>(1) <b><a href="/docs/linux/man/1-pdfsig/">pdfsig</a></b>(1), <b><a href="/docs/linux/man/1-pdfunite/">pdfunite</a></b>(1)</p>
