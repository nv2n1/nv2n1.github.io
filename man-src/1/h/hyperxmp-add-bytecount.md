---

title: "hyperxmp-add-bytecount(1)"
name: "hyperxmp-add-bytecount"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hyperxmp-add-bytecount/"
description: "hyperxmp-add-bytecount – adds/updates byteCount specification in XMP packet in PDF file."
---

<p>hyperxmp-add-bytecount – adds/updates byteCount specification in XMP packet in PDF file.</p> <h2>SYNOPSIS</h2>
<pre><code>hyperxmp-add-bytecount [options] filename.pdf...</code></pre><h2>DESCRIPTION</h2>
<p><b>hyperxmp-add-bytecount</b> adds/updates the byteCount<b></b> <b>specification in the XMP packet in a PDF file(s), with byteCount</b> = file size. The XMP packet needs to be of, or compatible with, the format produced from a document that uses <a href="https://ctan.org/pkg/hyperxmp">the LaTeX hyperxmp package</a>.</p>
<p>If no XMP packet of a compatible form is found in the PDF file, no change is made to the file.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-help</b></dt> 
<dd>Write usage summary and exit.</dd> 
<dt><b>-version</b></dt> 
<dd>Output version information and exit.</dd>
</dl> <h2>BUGS</h2>
<p>Email bug reports to <a href="mailto:jcc8@psu.edu">John Collins</a> and/or <a href="mailto:scott+hyxmp@pakin.org">Scott Pakin</a>.</p>
