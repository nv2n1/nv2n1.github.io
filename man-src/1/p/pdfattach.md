---

title: "pdfattach(1)"
name: "pdfattach"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pdfattach/"
description: "pdfattach – Portable Document Format (PDF) document embedded file creator (version 3.03)"
---

<p>pdfattach – Portable Document Format (PDF) document embedded file creator (version 3.03)</p> <h2>SYNOPSIS</h2>
<pre><code>pdfattach [options] input-PDF-file file-to-attach
    output-PDF-file</code></pre><h2>DESCRIPTION</h2>
<p><b>Pdfattach</b> adds a new embedded file (attachment) to an existing Portable Document Format (PDF) file.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-replace</b></dt> 
<dd>Replace embedded file with same name (if it exists)</dd> 
<dt><b>-v</b></dt> 
<dd>Print copyright and version information.</dd> 
<dt><b>-h</b></dt> 
<dd>Print usage information. (<b>-help</b> and <b>--help</b> are equivalent.)</dd>
</dl> <h2>EXIT CODES</h2>
<dl> 
<dt>0</dt> 
<dd>No error.</dd> 
<dt>1</dt> 
<dd>Error opening input PDF file.</dd> 
<dt>2</dt> 
<dd>Error opening file to attach.</dd> 
<dt>3</dt> 
<dd>Output file already exists.</dd> 
<dt>3</dt> 
<dd>There is already an attached file with that name.</dd> 
<dt>5</dt> 
<dd>Error saving the output file.</dd>
</dl> <h2>AUTHOR</h2>
<p>The pdfattach software and documentation are copyright 2019 The Poppler developers</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pdfdetach/">pdfdetach</a></b>(1), <b><a href="/docs/linux/man/1-pdfimages/">pdfimages</a></b>(1), <b><a href="/docs/linux/man/1-pdfinfo/">pdfinfo</a></b>(1), <b><a href="/docs/linux/man/1-pdftocairo/">pdftocairo</a></b>(1), <b><a href="/docs/linux/man/1-pdftohtml/">pdftohtml</a></b>(1), <b><a href="/docs/linux/man/1-pdftoppm/">pdftoppm</a></b>(1), <b><a href="/docs/linux/man/1-pdftops/">pdftops</a></b>(1), <b><a href="/docs/linux/man/1-pdftotext/">pdftotext</a></b>(1) <b><a href="/docs/linux/man/1-pdfseparate/">pdfseparate</a></b>(1), <b><a href="/docs/linux/man/1-pdfsig/">pdfsig</a></b>(1), <b><a href="/docs/linux/man/1-pdfunite/">pdfunite</a></b>(1)</p>
