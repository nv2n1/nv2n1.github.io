---

title: "flpsed(1)"
name: "flpsed"
section: "1"
letter: "f"
url: "/docs/linux/man/1-flpsed/"
description: "flpsed – annotate PostScript and PDF files"
---

<p><code>flpsed</code> – annotate PostScript and PDF files</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>flpsed</code></td> <td>[<code>-bdh</code>] [<code>-t</code> <var>tag=value</var>] [<code>-z</code> <var>zoom</var>] [<var>infile</var>] [<var>outfile</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>flpsed</code> utility allows one to annotate Postscript files. PDF files can be imported using the pdftops and exported using the ps2pdf utility. If the document was saved in Postscript format, added text can be reedited later. <code>flpsed</code> is useful for filling in forms or adding short comments. Batch mode can be used to automate form filling.</p>
<p>The options are as follows:</p>
<dl> 
<dt><code>-b</code></dt> 
<dd>Batch mode (no GUI). In batch mode <code>flpsed</code> reads from stdin, if no <var>infile</var> is specified. Batch mode is useful in combination with the <var>file ...</var> <code>-t</code> option.</dd> 
<dt><code>-d</code></dt> 
<dd>Dump tags and values from a document to stdout (implies <code>-b</code> ).</dd> 
<dt><code>-h</code></dt> 
<dd>Show short help text.</dd> 
<dt><code>-t</code> <var>tag=value</var></dt> 
<dd>Set text to <var>value</var> where tag is <var>tag</var> Multiple <code>-t</code> options are allowed.</dd> 
<dt><code>-z</code> <var>zoom</var></dt> 
<dd>Set initial zoom value in percent.</dd> 
<dt><code>-geometry</code> <var>WxH+X+Y</var></dt> 
<dd>Set initial geometry.</dd> 
<dt><code>-iconic</code></dt> 
<dd>Start iconified.</dd> 
<dt><code>-scheme</code> <var>string</var></dt> 
<dd>Use fltk scheme <var>string</var> Currently fltk supports &quot;plastic&quot; and &quot;gtk+&quot;.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The <code>flpsed</code> utility exits 0 on success, and &gt;0 if an error occurs.</p> <h2>EXAMPLES</h2>
<p>The command:</p>

<p><code>flpsed file1</code></p>
<p>will start flpsed and load file1 for interactive editing.</p>
<p>The command:</p>

<p><code>flpsed -b -t foo=bar file1 file2</code></p>
<p>will set the text of all text fields in file1 carrying the tag &quot;foo&quot; to &quot;bar&quot; and write the resulting Postscript document to file2</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-pdftops/">pdftops</a>(1), <a href="/docs/linux/man/1-ps2pdf/">ps2pdf</a>(1)</p> <h2>AUTHOR</h2>
<p>Johannes Hofmann &lt;Johannes.Hofmann@gmx.de&gt;</p>
