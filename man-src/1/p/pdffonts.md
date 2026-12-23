---

title: "pdffonts(1)"
name: "pdffonts"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pdffonts/"
description: "pdffonts – Portable Document Format (PDF) font analyzer (version 3.03)"
---

<p>pdffonts – Portable Document Format (PDF) font analyzer (version 3.03)</p> <h2>SYNOPSIS</h2>
<pre><code>pdffonts [options] [PDF-file]</code></pre><h2>DESCRIPTION</h2>
<p><b>Pdffonts</b> lists the fonts used in a Portable Document Format (PDF) file along with various information for each font.</p>
<p>If <i>PDF-file</i> is ´-', it reads the PDF file from stdin.</p>
<p>The following information is listed for each font:</p>
<dl> 
<dt><b>name</b></dt> 
<dd>the font name, exactly as given in the PDF file (potentially including a subset prefix)</dd> 
<dt><b>type</b></dt> 
<dd>the font type – see below for details</dd> 
<dt><b>encoding</b></dt> 
<dd>the font encoding</dd> 
<dt><b>emb</b></dt> 
<dd>&quot;yes&quot; if the font is embedded in the PDF file</dd> 
<dt><b>sub</b></dt> 
<dd>&quot;yes&quot; if the font is a subset</dd> 
<dt><b>uni</b></dt> 
<dd>&quot;yes&quot; if there is an explicit &quot;ToUnicode&quot; map in the PDF file (the absence of a ToUnicode map doesn't necessarily mean that the text can't be converted to Unicode)</dd> 
<dt><b>object ID</b></dt> 
<dd>the font dictionary object ID (number and generation)</dd>
</dl>
<p>PDF files can contain the following types of fonts:</p>

<p>Type 1</p>
<p>Type 1C – aka Compact Font Format (CFF)</p>
<p>Type 3</p>
<p>TrueType</p>
<p>CID Type 0 – 16-bit font with no specified type</p>
<p>CID Type 0C – 16-bit PostScript CFF font</p>
<p>CID TrueType – 16-bit TrueType font</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-f</b><i> number</i></dt> 
<dd>Specifies the first page to analyze.</dd> 
<dt><b>-l</b><i> number</i></dt> 
<dd>Specifies the last page to analyze.</dd> 
<dt><b>-subst</b></dt> 
<dd>List the substitute fonts that poppler will use for non embedded fonts.</dd> 
<dt><b>-opw</b><i> password</i></dt> 
<dd>Specify the owner password for the PDF file. Providing this will bypass all security restrictions.</dd> 
<dt><b>-upw</b><i> password</i></dt> 
<dd>Specify the user password for the PDF file.</dd> 
<dt><b>-v</b></dt> 
<dd>Print copyright and version information.</dd> 
<dt><b>-h</b></dt> 
<dd>Print usage information. (<b>-help</b> and <b>--help</b> are equivalent.)</dd>
</dl> <h2>EXIT CODES</h2>
<p>The Xpdf tools use the following exit codes:</p>
<dl> 
<dt>0</dt> 
<dd>No error.</dd> 
<dt>1</dt> 
<dd>Error opening a PDF file.</dd> 
<dt>2</dt> 
<dd>Error opening an output file.</dd> 
<dt>3</dt> 
<dd>Error related to PDF permissions.</dd> 
<dt>99</dt> 
<dd>Other error.</dd>
</dl> <h2>AUTHOR</h2>
<p>The pdffonts software and documentation are copyright 1996–2011 Glyph &amp; Cog, LLC.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pdfdetach/">pdfdetach</a></b>(1), <b><a href="/docs/linux/man/1-pdfimages/">pdfimages</a></b>(1), <b><a href="/docs/linux/man/1-pdfinfo/">pdfinfo</a></b>(1), <b><a href="/docs/linux/man/1-pdftocairo/">pdftocairo</a></b>(1), <b><a href="/docs/linux/man/1-pdftohtml/">pdftohtml</a></b>(1), <b><a href="/docs/linux/man/1-pdftoppm/">pdftoppm</a></b>(1), <b><a href="/docs/linux/man/1-pdftops/">pdftops</a></b>(1), <b><a href="/docs/linux/man/1-pdftotext/">pdftotext</a></b>(1), <b><a href="/docs/linux/man/1-pdfseparate/">pdfseparate</a></b>(1), <b><a href="/docs/linux/man/1-pdfsig/">pdfsig</a></b>(1), <b><a href="/docs/linux/man/1-pdfunite/">pdfunite</a></b>(1)</p>
