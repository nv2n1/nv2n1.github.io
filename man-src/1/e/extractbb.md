---

title: "extractbb(1)"
name: "extractbb"
section: "1"
letter: "e"
url: "/docs/linux/man/1-extractbb/"
description: "extractbb, ebb – extract bounding box information from graphics files"
---

<p>extractbb, ebb – extract bounding box information from graphics files</p> <h2>SYNOPSIS</h2>
<pre><code>extractbb [-v|-q] [-O]
    [-m|-x] file...</code></pre><h2>DESCRIPTION</h2>
<p>For each <small>JPEG</small>, <small>PNG</small>, or <small>PDF</small> file given on the command line, <b>extractbb</b> extracts the bounding box information and writes it into a file with extension <b>.xbb</b>, together with some header information. These files can then be used by <b>dvipdfmx</b> or other programs. For <small>PDF</small> files, the number of pages and the <small>PDF</small> version number are reported as well. The input filename extension may be in upper or lower case.</p>
<p>If called as <b>ebb</b>, the output is written in the ``bb'' format (and with extension <b>.bb</b>) as used by <b>dvipdfm</b>. <b>Xbb</b> may be defined as a synonym for <b>extractbb</b> on your system.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-v</b></dt> 
<dd>Be verbose.</dd> 
<dt><b>-q</b></dt> 
<dd>Be quiet.</dd> 
<dt><b>-O</b></dt> 
<dd>Write output to standard output.</dd> 
<dt><b>-m</b></dt> 
<dd>Write output in dvipdfm's ``bb'' format.</dd> 
<dt><b>-x</b></dt> 
<dd>Write output in dvipdfmx's ``xbb'' format (default), which is the same as that used by pdfTeX.</dd>
</dl> <h2>OUTPUT FORMATS</h2>
<p>Here are more details about the bb and xbb formats:</p>
<p>The original ebb (from dvipdfm) ignored density information in bitmap images, and generated bounding boxes with 100px = 72bp = 1in. Unfortunately, screenshots (especially) tend to look bad with this approach.</p>
<p>So, extractbb (from dvipdfmx) uses density information if present. Otherwise, it generates bounding box with 100px = 100bp. This is what pdfTeX does.</p> <h2>BUGS</h2>
<p>There is currently no way to specify which bounding box is taken for <small>PDF</small> files. It will always be the first one from the following list: ArtBox, TrimBox, BleedBox, MediaBox. (Often only MediaBox is defined.) Moreover, the reported bounding box always refers to the first page in a <small>PDF</small> file.</p> <h2>AUTHOR</h2>
<p><b>extractbb</b> was written by the DVIPDFMx project team &lt;dvipdfmx@ktug.or.kr&gt;, based on the program <b>ebb</b> by Mark A. Wicks.</p>
<p>This manual page was also written by the DVIPDFMx project team, based on a manual page Frank Küster &lt;frank@kuesterei.ch&gt; wrote for the Debian GNU/Linux system. It may be used, modified, and/or redistributed by others without contacting the authors.</p>
