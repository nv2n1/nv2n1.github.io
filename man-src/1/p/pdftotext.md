---

title: "pdftotext(1)"
name: "pdftotext"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pdftotext/"
description: "pdftotext – Portable Document Format (PDF) to text converter (version 3.03)"
---

<p>pdftotext – Portable Document Format (PDF) to text converter (version 3.03)</p> <h2>SYNOPSIS</h2>
<pre><code>pdftotext [options] PDF-file [text-file]</code></pre><h2>DESCRIPTION</h2>
<p><b>Pdftotext</b> converts Portable Document Format (PDF) files to plain text.</p>
<p>Pdftotext reads the PDF file, <i>PDF-file</i>, and writes a text file, <i>text-file</i>. If <i>text-file</i> is not specified, pdftotext converts <i>file.pdf</i> to <i>file.txt</i>. If <i>text-file</i> is ´-', the text is sent to stdout. If <i>PDF-file</i> is ´-', it reads the PDF file from stdin.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-f</b><i> number</i></dt> 
<dd>Specifies the first page to convert.</dd> 
<dt><b>-l</b><i> number</i></dt> 
<dd>Specifies the last page to convert.</dd> 
<dt><b>-r</b><i> number</i></dt> 
<dd>Specifies the resolution, in DPI. The default is 72 DPI.</dd> 
<dt><b>-x</b><i> number</i></dt> 
<dd>Specifies the x-coordinate of the crop area top left corner</dd> 
<dt><b>-y</b><i> number</i></dt> 
<dd>Specifies the y-coordinate of the crop area top left corner</dd> 
<dt><b>-W</b><i> number</i></dt> 
<dd>Specifies the width of crop area in pixels (default is 0)</dd> 
<dt><b>-H</b><i> number</i></dt> 
<dd>Specifies the height of crop area in pixels (default is 0)</dd> 
<dt><b>-layout</b></dt> 
<dd>Maintain (as best as possible) the original physical layout of the text. The default is to ´undo' physical layout (columns, hyphenation, etc.) and output the text in reading order.</dd> 
<dt><b>-fixed</b><i> number</i></dt> 
<dd>Assume fixed-pitch (or tabular) text, with the specified character width (in points). This forces physical layout mode.</dd> 
<dt><b>-raw</b></dt> 
<dd>Keep the text in content stream order. This is a hack which often &quot;undoes&quot; column formatting, etc. Use of raw mode is no longer recommended.</dd> 
<dt><b>-remove-hyphens</b><i> mode</i></dt> 
<dd>Controls end-of-line hyphen handling. <i>mode</i> is one of:</dd>
</dl> <dl> 
<dt><b>all</b></dt> 
<dd>Remove end-of-line hyphens (U+002D, U+2010, U+FE63, U+FF0D) and Unicode soft hyphens (U+00AD), merging words across lines (default).</dd> 
<dt><b>soft</b></dt> 
<dd>Remove only Unicode soft hyphens (U+00AD), merging words across lines. ASCII and other hyphen characters are preserved.</dd> 
<dt><b>none</b></dt> 
<dd>Keep all end-of-line hyphens and line breaks unchanged.</dd>
</dl> <p>This option has no effect in -raw or -layout mode.</p>
<dl> 
<dt><b>-nodiag</b></dt> 
<dd>Discard diagonal text (i.e., text that is not close to one of the 0, 90, 180, or 270 degree axes). This is useful for skipping watermarks drawn on body text.</dd> 
<dt><b>-htmlmeta</b></dt> 
<dd>Generate a simple HTML file, including the meta information. This simply wraps the text in &lt;pre&gt; and &lt;/pre&gt; and prepends the meta headers.</dd> 
<dt><b>-bbox</b></dt> 
<dd>Generate an XHTML file containing bounding box information for each word in the file.</dd> 
<dt><b>-bbox-layout</b></dt> 
<dd>Generate an XHTML file containing bounding box information for each block, line, and word in the file.</dd> 
<dt><b>-tsv</b></dt> 
<dd>Generate a TSV file containing the bounding box information for each block, line, and word in the file.</dd> 
<dt><b>-cropbox</b></dt> 
<dd>Use the crop box rather than the media box with -bbox and -bbox-layout.</dd> 
<dt><b>-colspacing</b><i> number</i></dt> 
<dd>Specifies how much spacing we allow after a word before considering adjacent text to be a new column, measured as a fraction of the font size. Current default is 0.7, old releases had a 0.3 default.</dd> 
<dt><b>-enc</b><i> encoding-name</i></dt> 
<dd>Sets the encoding to use for text output. This defaults to &quot;UTF-8&quot;.</dd> 
<dt><b>-listenc</b></dt> 
<dd>Lists the available encodings</dd> 
<dt><b>-eol</b><i> unix | dos | mac</i></dt> 
<dd>Sets the end-of-line convention to use for text output.</dd> 
<dt><b>-nopgbrk</b></dt> 
<dd>Don't insert page breaks (form feed characters) between pages.</dd> 
<dt><b>-opw</b><i> password</i></dt> 
<dd>Specify the owner password for the PDF file. Providing this will bypass all security restrictions.</dd> 
<dt><b>-upw</b><i> password</i></dt> 
<dd>Specify the user password for the PDF file.</dd> 
<dt><b>-q</b></dt> 
<dd>Don't print any messages or errors.</dd> 
<dt><b>-v</b></dt> 
<dd>Print copyright and version information.</dd> 
<dt><b>-h</b></dt> 
<dd>Print usage information. (<b>-help</b> and <b>--help</b> are equivalent.)</dd>
</dl> <h2>BUGS</h2>
<p>Some PDF files contain fonts whose encodings have been mangled beyond recognition. There is no way (short of OCR) to extract text from these files.</p> <h2>EXIT CODES</h2>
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
<p>The pdftotext software and documentation are copyright 1996-2011 Glyph &amp; Cog, LLC.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pdfdetach/">pdfdetach</a></b>(1), <b><a href="/docs/linux/man/1-pdffonts/">pdffonts</a></b>(1), <b><a href="/docs/linux/man/1-pdfimages/">pdfimages</a></b>(1), <b><a href="/docs/linux/man/1-pdfinfo/">pdfinfo</a></b>(1), <b><a href="/docs/linux/man/1-pdftocairo/">pdftocairo</a></b>(1), <b><a href="/docs/linux/man/1-pdftohtml/">pdftohtml</a></b>(1), <b><a href="/docs/linux/man/1-pdftoppm/">pdftoppm</a></b>(1), <b><a href="/docs/linux/man/1-pdftops/">pdftops</a></b>(1), <b><a href="/docs/linux/man/1-pdfseparate/">pdfseparate</a></b>(1), <b><a href="/docs/linux/man/1-pdfsig/">pdfsig</a></b>(1), <b><a href="/docs/linux/man/1-pdfunite/">pdfunite</a></b>(1)</p>
