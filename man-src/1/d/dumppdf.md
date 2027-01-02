---
title: "dumppdf(1)"
name: "dumppdf"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dumppdf/"
description: "dumppdf – dumps internal contents of a PDF files"
---

<p>dumppdf – dumps internal contents of a PDF files</p> <h2>SYNOPSIS</h2>
<pre><code>dumppdf [option...] file...</code></pre><h2>DESCRIPTION</h2>
<p><b>dumppdf</b> dumps the internal contents of a PDF file in pseudo-XML format. This program is primarily for debugging purposes, but it's also possible to extract some meaningful contents</p> <h2>OPTIONS</h2>
<p><b>-a</b></p>
<p>Dump all the objects. By default only the document trailer is printed.</p>
<p><b>-i </b><b></b><i>objno[,objno,...]</i></p>
<p>Specifies PDF object IDs to display. Comma-separated IDs, or multiple <b>-i</b> options are accepted.</p>
<p><b>-p </b><b></b><i>pageno</i><b></b><i>[,pageno,...]</i></p>
<p>Specifies the comma-separated list of the page numbers to be extracted. Page numbers start at one. By default, it extracts text from all the pages.</p>
<p><b>-r</b>, <b>-b</b>, <b>-t</b></p>
<p>Specifies the output format of stream contents. Because the contents of stream objects can be very large, they are omitted when none of the options above is specified.</p><p>With <b>-r</b> option, the “raw” stream contents are dumped without decompression. With <b>-b</b> option, the decompressed contents are dumped as a binary blob. With <b>-t</b> option, the decompressed contents are dumped in a text format, similar to <b>repr()</b> manner. When <b>-r</b> or <b>-b</b> option is given, no stream header is displayed for the ease of saving it to a file.</p> <p><b>-T</b></p>
<p>Show the table of contents.</p>
<p><b>-P </b><b></b><i>password</i></p>
<p>Provides the user password to access PDF contents.</p>
<p><b>-d</b></p>
<p>Increase the debug level.</p> <h2>EXAMPLES</h2>
<p>Dump all the headers and contents, except stream objects:</p>
 <pre>$ <b>dumppdf</b> -a test.pdf</pre> <p>Dump the table of contents:</p>
 <pre>$ <b>dumppdf</b> -T test.pdf</pre> <p>Extract a JPEG image:</p>
 <pre>$ <b>dumppdf</b> -r -i6 test.pdf &gt; image.jpeg</pre>  <h2>SEE ALSO</h2>
<p><b>pdf2txt</b>(1)</p> <h2>AUTHORS</h2>
<p><b>Jakub Wilk</b> &lt;jwilk@debian.org&gt;</p>
<p>Wrote this manual page for the Debian system.</p>
<p><b>Yusuke Shinyama</b> &lt;yusuke@cs.nyu.edu&gt;</p>
<p>Author of PDFMiner and its original HTML documentation.</p>
