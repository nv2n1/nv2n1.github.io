---

title: "pdfinfo(1)"
name: "pdfinfo"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pdfinfo/"
description: "pdfinfo – Portable Document Format (PDF) document information extractor (version 3.03)"
---

<p>pdfinfo – Portable Document Format (PDF) document information extractor (version 3.03)</p> <h2>SYNOPSIS</h2>
<pre><code>pdfinfo [options] [PDF-file]</code></pre><h2>DESCRIPTION</h2>
<p><b>Pdfinfo</b> prints the contents of the ´Info' dictionary (plus some other useful information) from a Portable Document Format (PDF) file.</p>
<p>If <i>PDF-file</i> is ´-', it reads the PDF file from stdin.</p>
<p>The ´Info' dictionary contains the following values:</p>

<p>title</p>
<p>subject</p>
<p>keywords</p>
<p>author</p>
<p>creator</p>
<p>producer</p>
<p>creation date</p>
<p>modification date</p>
<p>In addition, the following information is printed:</p>

<p>custom metadata (yes/no)</p>
<p>metadata stream (yes/no)</p>
<p>tagged (yes/no)</p>
<p>userproperties (yes/no)</p>
<p>suspects (yes/no)</p>
<p>form (AcroForm / XFA / none)</p>
<p>javascript (yes/no)</p>
<p>page count</p>
<p>encrypted flag (yes/no)</p>
<p>print and copy permissions (if encrypted)</p>
<p>page size</p>
<p>file size</p>
<p>linearized (yes/no)</p>
<p>PDF version</p>
<p>metadata (only if requested)</p>
<p>The options -listenc, -meta, -js, -struct, and -struct-text only print the requested information. The 'Info' dictionary and related data listed above is not printed. At most one of these five options may be used.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-f</b><i> number</i></dt> 
<dd>Specifies the first page to examine. If multiple pages are requested using the &quot;-f&quot; and &quot;-l&quot; options, the size of each requested page (and, optionally, the bounding boxes for each requested page) are printed. Otherwise, only page one is examined.</dd> 
<dt><b>-l</b><i> number</i></dt> 
<dd>Specifies the last page to examine.</dd> 
<dt><b>-box</b></dt> 
<dd>Prints the page box bounding boxes: MediaBox, CropBox, BleedBox, TrimBox, and ArtBox.</dd> 
<dt><b>-meta</b></dt> 
<dd>Prints document-level metadata. (This is the &quot;Metadata&quot; stream from the PDF file's Catalog object.)</dd> 
<dt><b>-custom</b></dt> 
<dd>Prints custom and standard metadata.</dd> 
<dt><b>-js</b></dt> 
<dd>Prints all JavaScript in the PDF.</dd> 
<dt><b>-struct</b></dt> 
<dd>Prints the logical document structure of a Tagged-PDF file.</dd> 
<dt><b>-struct-text</b></dt> 
<dd>Print the textual content along with the document structure of a Tagged-PDF file. Note that extracting text this way might be slow for big PDF files. (Implies <b>-struct</b>.)</dd> 
<dt><b>-url</b></dt> 
<dd>Print all URLs in the PDF. Only the URL types supported by Poppler are listed. Currently, this is limited to Annotations. Note: only URLs referenced by the PDF objects such as Link Annotations are listed. pdfinfo does not attempt to extract strings matching http://... from the text content.</dd> 
<dt><b>-isodates</b></dt> 
<dd>Prints dates in ISO-8601 format (including the time zone).</dd> 
<dt><b>-rawdates</b></dt> 
<dd>Prints the raw (undecoded) date strings, directly from the PDF file.</dd> 
<dt><b>-dests</b></dt> 
<dd>Print a list of all named destinations. If a page range is specified using &quot;-f&quot; and &quot;-l&quot;, only destinations in the page range are listed.</dd> 
<dt><b>-enc</b><i> encoding-name</i></dt> 
<dd>Sets the encoding to use for text output. This defaults to &quot;UTF-8&quot;.</dd> 
<dt><b>-listenc</b></dt> 
<dd>Lits the available encodings</dd> 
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
<p>The pdfinfo software and documentation are copyright 1996-2011 Glyph &amp; Cog, LLC.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pdfdetach/">pdfdetach</a></b>(1), <b><a href="/docs/linux/man/1-pdffonts/">pdffonts</a></b>(1), <b><a href="/docs/linux/man/1-pdfimages/">pdfimages</a></b>(1), <b><a href="/docs/linux/man/1-pdftocairo/">pdftocairo</a></b>(1), <b><a href="/docs/linux/man/1-pdftohtml/">pdftohtml</a></b>(1), <b><a href="/docs/linux/man/1-pdftoppm/">pdftoppm</a></b>(1), <b><a href="/docs/linux/man/1-pdftops/">pdftops</a></b>(1), <b><a href="/docs/linux/man/1-pdftotext/">pdftotext</a></b>(1) <b><a href="/docs/linux/man/1-pdfseparate/">pdfseparate</a></b>(1), <b><a href="/docs/linux/man/1-pdfsig/">pdfsig</a></b>(1), <b><a href="/docs/linux/man/1-pdfunite/">pdfunite</a></b>(1)</p>
